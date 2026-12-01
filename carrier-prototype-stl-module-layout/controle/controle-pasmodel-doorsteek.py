#!/usr/bin/env python3
"""Check basic bounds and socket/mount hole vertices in the bare-PCB STL.

Run with KiCad's bundled Python. This checks paired oriented edges and samples
vertex positions, not self-intersections, printing tolerance or assembly fit.
"""
from pathlib import Path
from collections import Counter
import math
import re
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
text = (root / 'PCB-pasmodel-doorsteek-1.6mm.stl').read_text()
vertices = [tuple(map(float, values)) for values in re.findall(
    r'(?m)^\s*vertex\s+([-+\d.eE]+)\s+([-+\d.eE]+)\s+([-+\d.eE]+)', text)]
assert vertices and len(vertices) % 3 == 0
edges = Counter()
directed = Counter()
rounded = [tuple(round(value, 6) for value in p) for p in vertices]
for i in range(0, len(rounded), 3):
    a, b, c = rounded[i:i+3]
    assert len({a, b, c}) == 3, ('Degenerate triangle', i // 3)
    for left, right in ((a, b), (b, c), (c, a)):
        edges[tuple(sorted((left, right)))] += 1
        directed[(left, right)] += 1
assert all(count == 2 and directed[(a, b)] == directed[(b, a)]
           for (a, b), count in edges.items()), 'Mesh contains unpaired or inconsistent edges.'
bounds = tuple((min(p[i] for p in vertices), max(p[i] for p in vertices)) for i in range(3))
assert all(abs(a-b) < .001 for actual, expected in zip(bounds, ((100.85,149.15),(-162.,-100.8),(0.,1.6)))
           for a,b in zip(actual,expected)), bounds
board = pcbnew.LoadBoard(str(root / 'carrier_doorsteek.kicad_pcb'))
fps = {f.GetReference(): f for f in board.GetFootprints()}
count = 0
for ref in ('J1', 'J2', 'H1', 'H2', 'H3', 'H4', 'H5', 'H6'):
    for pad in fps[ref].Pads():
        pos = pad.GetPosition()
        cx, cy = pcbnew.ToMM(pos.x), -pcbnew.ToMM(pos.y)
        radius = pcbnew.ToMM(pad.GetDrillSize().x) / 2
        for z_target in (0., 1.6):
            hits = {(round(x,4), round(y,4)) for x,y,z in vertices
                    if abs(z-z_target) < .0005 and abs(math.hypot(x-cx,y-cy)-radius) < .001}
            assert len(hits) >= 12, (ref, pad.GetNumber(), z_target, len(hits))
        count += 1
assert count == 44
print('Bare PCB STL bounds: 48.30 x 61.20 x 1.60 mm.')
print('Both faces contain rings at all 38 pass-through socket holes and 6 mounting holes.')
print(f'{len(edges)} rounded mesh edges occur twice, with consistent orientation.')
print('This does not detect all self-intersections or validate tolerances and enclosure assembly.')
