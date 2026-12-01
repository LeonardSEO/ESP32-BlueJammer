#!/usr/bin/env python3
"""Check KiCad's placed export of the provisional Samtec socket envelopes.

Run with KiCad's bundled Python; pass the path to kicad-cli if it is not on
PATH. This checks nominal envelope positions, not mating cavities or real parts.
"""
from pathlib import Path
import argparse
import re
import shutil
import subprocess
import tempfile
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--cli', default=shutil.which('kicad-cli') or
    '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli')
args = parser.parse_args()
model = '${KIPRJMOD}/CarrierLocal.3dshapes/SSW_119_nominaal_envelop.step'
assert (root / 'carrier_prototype.kicad_pcb').read_text().count(model) == 2
assert (root / 'CarrierLocal.pretty/DevKit_PinSocket_1x19.kicad_mod').read_text().count(model) == 1
board = pcbnew.LoadBoard(str(root / 'carrier_prototype.kicad_pcb'))
fps = {f.GetReference(): f for f in board.GetFootprints()}
with tempfile.TemporaryDirectory(prefix='socket-3d-check-') as temporary:
    out = Path(temporary) / 'sockets.stl'
    result = subprocess.run([args.cli, 'pcb', 'export', 'stl', '--no-board-body',
                             '--component-filter', 'J1,J2', '-o', str(out),
                             str(root / 'carrier_prototype.kicad_pcb')],
                            capture_output=True, text=True)
    if result.returncode or not out.is_file():
        raise SystemExit(result.stdout + result.stderr)
    vertices = [tuple(map(float, x)) for x in re.findall(
        r'(?m)^\s*vertex\s+([-+\d.eE]+)\s+([-+\d.eE]+)\s+([-+\d.eE]+)', out.read_text())]
assert len(vertices) == 480 * 3, ('Unexpected proxy triangle count', len(vertices) // 3)
levels = sorted({round(z, 4) for _, _, z in vertices})
assert len(levels) == 3 and abs((levels[1]-levels[0])-2.64) < .001
assert abs((levels[2]-levels[1])-8.51) < .001, levels
bottom = {(round(x,4), round(y,4)) for x,y,z in vertices if abs(z-levels[0]) < .0001}
top = {(round(x,4), round(y,4)) for x,y,z in vertices if abs(z-levels[2]) < .0001}
expected_bottom = set()
expected_top = set()
for ref in ('J1', 'J2'):
    fp = fps[ref]
    pads = list(fp.Pads())
    assert len(pads) == 19
    xs = [pcbnew.ToMM(p.GetPosition().x) for p in pads]
    y = -pcbnew.ToMM(fp.GetPosition().y)
    for pad in pads:
        pos = pad.GetPosition()
        x, yy = pcbnew.ToMM(pos.x), -pcbnew.ToMM(pos.y)
        expected_bottom.update((round(x+dx,4), round(yy+dy,4))
            for dx in (-.395,.395) for dy in (-.395,.395))
    expected_top.update((round(x,4), round(yy,4))
        for x in (min(xs)-1.525,max(xs)+1.525) for yy in (y-1.205,y+1.205))
assert bottom == expected_bottom, ('Tail position mismatch', bottom ^ expected_bottom)
assert top == expected_top, ('Body extent mismatch', top ^ expected_top)
print('KiCad exported two nominal 48.77 x 2.41 x 8.51 mm bodies on J1/J2.')
print('38 square tail envelopes align with the 38 PCB pads; each extends 2.64 mm.')
print('These are solid bounding proxies; real cavities, contacts, tolerances and fit are not modeled.')
