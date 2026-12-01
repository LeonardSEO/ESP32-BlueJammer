#!/usr/bin/env python3
"""Illustrative SW2/DIY-shell clearance, not an assembled or printed fit test.

Uses the published nominal SKHHDTA010 envelope and the selected unmodified
STL, with the alignment assumptions of controle-passing.py. Run the separate
controle-netten.py with KiCad Python to check the actual SW2 pads and drill.
Requires NumPy and SciPy.
"""
from pathlib import Path
import math
import re
import runpy
import numpy as np
from scipy.ndimage import distance_transform_edt, find_objects, label

root = Path(__file__).resolve().parents[1]
board = (root / 'carrier_prototype.kicad_pcb').read_text()
blocks = re.findall(r'(?ms)^\t\(footprint "CarrierLocal:SW2_SKHHDTA010"\n(.*?)^\t\)', board)
if len(blocks) != 1 or '(property "Reference" "SW2"' not in blocks[0]:
    raise SystemExit('SW2 footprint changed; review the switch fit study.')
at = re.search(r'\(at\s+([-\d.]+)\s+([-\d.]+)(?:\s+([-\d.]+))?\)', blocks[0])
if not at or (float(at[1]), float(at[2]), float(at[3] or 0)) != (129.65, 130.9, 0.):
    raise SystemExit('SW2 position or orientation changed; review the switch fit study.')
if 'steun_boven_z = 6.2;' not in (root / 'behuizing-vepando-concept.scad').read_text():
    raise SystemExit('The assumed board depth changed; review the switch fit study.')
e = runpy.run_path(str(root / 'controle/controle-passing.py'))
X, Y, section, top, bottom = (e[k] for k in ('X', 'Y', 'section', 'top', 'bottom'))
# KiCad footprint body centre and 3MF/STL case-local coordinates.
cx, cy = 129.65 + 3.25 - 125, 130.9 + 2.25 - 135
openings = []
for depth in (.2, .5, 1., 1.5):
    solid = section(top, depth)
    regions, _ = label(~solid)
    ix, iy = int(np.argmin(abs(X - 7.85))), int(np.argmin(abs(Y + 2.95)))
    index = regions[iy, ix]
    if index == 0:
        raise SystemExit(f'Expected front opening missing at depth {depth}.')
    slices = find_objects(regions)[index - 1]
    yy, xx = slices
    if yy.start == 0 or xx.start == 0 or yy.stop == len(Y) or xx.stop == len(X):
        raise SystemExit('Opening connects to the exterior; bounding box is ambiguous.')
    xcentre = (X[xx.start] + X[xx.stop - 1]) / 2
    ycentre = (Y[yy.start] + Y[yy.stop - 1]) / 2
    width, height = (xx.stop - xx.start) * .1, (yy.stop - yy.start) * .1
    openings.append((xcentre, ycentre, width, height))
hx, hy, width, height = min(openings, key=lambda a: min(a[2:]))
offset = math.hypot(cx - hx, cy - hy)
# Nominal SKHHDTA010 stem diameter 3.0 mm: planar estimate, not a physical fit.
margin = min(width, height) / 2 - 1.5 - offset
print(f'SW2 body centre relative to case: ({cx:.2f}, {cy:.2f}) mm')
print(f'Nearby front opening: approximately {width:.2f} x {height:.2f} mm, centre ({hx:.2f}, {hy:.2f}) mm')
print(f'Centre offset: {offset:.2f} mm; ideal 3 mm round stem nominal planar margin: {margin:.2f} mm')
print('A 13.0 mm stem begins approximately 3.2 mm below the outer face at the assumed PCB depth.')
# Nominal 6x6x3.5 mm body and 3 mm stem, expanded by 0.5 mm in X/Y/depth.
body = (X[None,:] >= cx - 3.5) & (X[None,:] <= cx + 3.5) & (Y[:,None] >= cy - 3.5) & (Y[:,None] <= cy + 3.5)
stem = (X[None,:] - cx)**2 + (Y[:,None] - cy)**2 <= 2.0**2
for name, area, low, high in [('body', body, 12.2, 16.7), ('stem', stem, 2.7, 13.2)]:
    minimum = float('inf')
    for depth in np.arange(low, high + .001, .2):
        solid = section(top, depth)
        for floor in (23.75, 24., 24.25):
            back = floor - depth
            if 0 < back < 14.5:
                solid |= section(bottom, back)
        if (area & solid).any():
            raise SystemExit(f'{name} expanded envelope intersects shell at depth {depth:.2f} mm')
        minimum = min(minimum, float((distance_transform_edt(~solid) * .1)[area].min()))
    print(f'{name} plus 0.5 mm envelope: no sampled shell collision; minimum additional XY distance {minimum:.2f} mm')
print('An actual actuator, cap, tolerances, circuit, case assembly and the use of this opening remain unverified.')
