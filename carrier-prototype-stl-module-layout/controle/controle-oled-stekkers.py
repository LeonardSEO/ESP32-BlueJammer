#!/usr/bin/env python3
"""Sample example mated OLED-side JST-SH envelopes against the DIY STL.

This does not identify the delivered cable/connector, check the board-end
Dupont sockets, model wires/bend radius, or establish a physical fit.
Requires NumPy and SciPy.
"""
from pathlib import Path
import math
import re
import numpy as np
from scipy.ndimage import distance_transform_edt

root = Path(__file__).resolve().parents[1]
scad = (root / 'behuizing-vepando-concept.scad').read_text()
for text in ('oled_print_voorkant = 4.0;', 'oled_steun_diameter = 3.2;',
             'oled_gaten = [[-12.315, 3.389], [-12.315, 30.059], [11.815, 3.389], [11.815, 30.059]];'):
    if text not in scad:
        raise SystemExit(f'Support assumption changed: {text}')
board = (root / 'carrier_doorsteek.kicad_pcb').read_text()
blocks = re.findall(r'(?ms)^\t\(footprint "Connector_PinHeader_2.54mm:PinHeader_1x0[234]_P2.54mm_Vertical"\n(.*?)^\t\)', board)
positions = {}
for block in blocks:
    ref = re.search(r'\(property "Reference" "(J[345])"', block)
    at = re.search(r'\(at\s+([-\d.]+)\s+([-\d.]+)(?:\s+([-\d.]+))?\)', block)
    if ref and at:
        positions[ref.group(1)] = tuple(float(n or 0) for n in at.groups())
if positions != {'J3': (121.5, 131.5, 0.), 'J4': (115., 131.4, 0.), 'J5': (141.5, 131.1, 0.)}:
    raise SystemExit(f'Carrier headers changed: {positions}; reassess this study')
source = root / 'controle/controle-passing.py'
env = {'__file__': str(source), '__name__': '_case_geometry'}
exec(compile(source.read_text().split('# Read the actual rectangle and guard', 1)[0], str(source), 'exec'), env)
X, Y, section, top, bottom = (env[k] for k in ('X', 'Y', 'section', 'top', 'bottom'))

# Coordinates are in the centered STL frame used by controle-oled-326.py.
# Adafruit board rev 51ef8e: CONN4 at (2.54,16.51) R270 and CONN1 at
# (26.67,16.51) R90. Its package outline is 4.25 mm deep. JST's side-entry
# SH example is 6.25 mm mated in the insertion direction and 2.95 mm high.
# The 6.1 mm transverse bound covers the 6.0 mm nominal JST body and the
# Adafruit package drawing. This is a conservative box, not an actual STEP.
ports = {'CONN4 (left)': (-16.401, -10.151, 14.259, 20.359),
         'CONN1 (right)': (9.651, 15.901, 14.359, 20.459)}
guard = .5
pcb_front, pcb_thickness, mating_height = 4.0, 1.6, 2.95
near, far = pcb_front + pcb_thickness - guard, pcb_front + pcb_thickness + mating_height + guard
floor = 23.96
posts = [(-12.315, 3.389), (-12.315, 30.059), (11.815, 3.389), (11.815, 30.059)]
headers = {'J3': (-4.77, -2.23, -4.77, 5.39),
           'J4': (-11.27, -8.73, -4.87, .21),
           'J5': (15.23, 17.77, -5.17, 2.45)}

def point_rect_distance(cx, cy, rect):
    x0, x1, y0, y1 = rect
    return math.hypot(max(x0-cx, 0., cx-x1), max(y0-cy, 0., cy-y1))

def rect_distance(a, b):
    return math.hypot(max(a[0]-b[1], b[0]-a[1], 0.), max(a[2]-b[3], b[2]-a[3], 0.))

areas = {}
for name, (x0, x1, y0, y1) in ports.items():
    expanded = (x0-guard, x1+guard, y0-guard, y1+guard)
    mask = ((X[None, :] >= expanded[0]) & (X[None, :] <= expanded[1]) &
            (Y[:, None] >= expanded[2]) & (Y[:, None] <= expanded[3]))
    post_gap = min(point_rect_distance(cx, cy, expanded) - 1.6 for cx, cy in posts)
    header_gap = min(rect_distance(expanded, r) for r in headers.values())
    if min(post_gap, header_gap) <= 0:
        raise SystemExit(f'{name}: expanded connector overlaps a proposed post/header in XY')
    areas[name] = (mask, post_gap, header_gap)

minima = {name: float('inf') for name in ports}
hits = {name: 0 for name in ports}
for depth in np.round(np.append(np.arange(near, far, .1), far), 4):
    solid = section(top, float(depth))
    local = floor - depth
    if 0 < local < 14.5:
        solid |= section(bottom, float(local))
    xy_distance = distance_transform_edt(~solid) * .1
    for name, (mask, _, _) in areas.items():
        hits[name] += int((mask & solid).sum())
        minima[name] = min(minima[name], float(xy_distance[mask].min()))

for name, (_, post_gap, header_gap) in areas.items():
    print(f'{name}: {hits[name]} shell hits, min additional XY raster distance {minima[name]:.2f} mm')
    print(f'  expanded envelope vs OLED posts: {post_gap:.2f} mm; vs carrier header bodies: {header_gap:.2f} mm in XY')
    if hits[name]:
        raise SystemExit('Sampled shell overlap; reassess example.')
print(f'Assumptions: 1.6 mm OLED PCB, front at {pcb_front:.1f} mm, closure {floor:.2f} mm; guard {guard:.1f} mm.')
print('Wires, mating/board-end contacts, component protrusions, actual parts and physical assembly remain untested.')
