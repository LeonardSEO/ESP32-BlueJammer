#!/usr/bin/env python3
"""Compare these concept Gerbers and Excellon files with the KiCad board.

This is a targeted coordinate/count check, not a Gerber viewer or fab approval.
Run with KiCad's bundled Python after exporting the project with the documented
absolute-origin, metric, 4.6 Gerber and decimal Excellon settings.
"""
from collections import Counter, defaultdict
from pathlib import Path
import re
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
base = root / 'controle/gerber-concept/carrier_prototype'
board = pcbnew.LoadBoard(str(root / 'carrier_prototype.kicad_pcb'))
mm = pcbnew.ToMM
pt = lambda p: (round(mm(p.x), 6), round(-mm(p.y), 6))

def drills(path):
    text = path.read_text()
    assert 'METRIC' in text and 'G90' in text, path
    tools = {int(n): float(d) for n, d in re.findall(r'^T(\d+)C([0-9.]+)$', text, re.M)}
    result = Counter()
    active = None
    for line in text.splitlines():
        tool = re.fullmatch(r'T(\d+)', line)
        coord = re.fullmatch(r'X(-?[0-9.]+)Y(-?[0-9.]+)', line)
        if tool:
            active = int(tool.group(1))
        elif coord:
            assert active in tools
            result[(round(float(coord.group(1)), 6), round(float(coord.group(2)), 6), tools[active])] += 1
    return result

expected = {'PTH': Counter(), 'NPTH': Counter()}
paste = {'F': Counter(), 'B': Counter()}
for footprint in board.GetFootprints():
    for pad in footprint.Pads():
        position = pt(pad.GetPosition())
        if pad.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH):
            drill = pad.GetDrillSize()
            assert drill.x == drill.y, 'This check currently supports round holes only.'
            key = 'PTH' if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH else 'NPTH'
            drill_position = tuple(round(v, 3) for v in position)
            expected[key][(*drill_position, round(mm(drill.x), 3))] += 1
        for side, layer in (('F', pcbnew.F_Paste), ('B', pcbnew.B_Paste)):
            if pad.GetLayerSet().Contains(layer):
                paste[side][position] += 1
for track in board.GetTracks():
    if isinstance(track, pcbnew.PCB_VIA):
        position = tuple(round(v, 3) for v in pt(track.GetPosition()))
        expected['PTH'][(*position, round(mm(track.GetDrillValue()), 3))] += 1
for kind in ('PTH', 'NPTH'):
    actual = drills(Path(str(base) + f'-{kind}.drl'))
    assert actual == expected[kind], (kind, expected[kind] - actual, actual - expected[kind])
    print(f'{kind}: {sum(actual.values())} drill coordinates and diameters match the board.')

def flashes(path):
    text = path.read_text()
    assert '%FSLAX46Y46*%' in text and '%MOMM*%' in text, path
    return Counter((int(x) / 1e6, int(y) / 1e6)
                   for x, y in re.findall(r'^X(-?\d+)Y(-?\d+)D03\*$', text, re.M))
for side, ext in (('F', 'gtp'), ('B', 'gbp')):
    actual = flashes(Path(str(base) + f'-{side}_Paste.{ext}'))
    assert actual == paste[side], (side, paste[side] - actual, actual - paste[side])
    print(f'{side}.Paste: {sum(actual.values())} flashes match the board SMD pad locations.')

edge = Path(str(base) + '-Edge_Cuts.gm1').read_text()
assert '%FSLAX46Y46*%' in edge and '%MOMM*%' in edge
current = None
segments = []
for x, y, op in re.findall(r'^X(-?\d+)Y(-?\d+)D(0[12])\*$', edge, re.M):
    point = (int(x) / 1e6, int(y) / 1e6)
    if op == '02':
        current = point
    else:
        assert current is not None
        segments.append((current, point))
        current = point
degree = defaultdict(int)
for a, b in segments:
    degree[a] += 1
    degree[b] += 1
assert len(segments) == 4 and len(degree) == 4 and all(v == 2 for v in degree.values())
xs, ys = zip(*degree)
assert round(max(xs)-min(xs), 6) == 48.3 and round(max(ys)-min(ys), 6) == 61.2
print('Edge.Cuts: one four-segment, closed 48.30 x 61.20 mm outline by centreline.')
print('Paste aperture shapes, actual copper clearances, viewer alignment and fabrication remain to review.')
