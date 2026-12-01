#!/usr/bin/env python3
"""Investigate a *mechanical only* candidate envelope at provisional positions.

The Ebyte E01-ML01DP5 manufacturer drawing gives a board of 18 x 33.4 mm
without the SMA connector and a 3.68 mm body dimension. A solid rectangular
envelope is conservative; it is not the part's exact 3D shape. Pins, connector,
fasteners and tolerances are omitted. No RF connections are designed here.
Requires NumPy and SciPy.
"""
from pathlib import Path
import math
import runpy
import numpy as np

root = Path(__file__).resolve().parents[1]
scad = (root / 'behuizing-vepando-concept.scad').read_text()
for setting in ('steun_diameter = 4.8;', 'steun_begin_z = 1.0;', 'steun_boven_z = 6.2;',
                'samenstelling_bodem_diepte = 24.0;',
                'printgaten_behuizing = [[-21, -2.5], [21, -2.5], [-4.5, 24], [4.5, 24]];'):
    if setting not in scad:
        raise SystemExit('Support or closure assumption changed: ' + setting)
e = runpy.run_path(str(root / 'controle/controle-passing.py'))
X, Y, top, bottom, section = (e[k] for k in ('X', 'Y', 'top', 'bottom', 'section'))
floor = 24.0
supports = [(-21., -2.5), (21., -2.5), (-4.5, 24.), (4.5, 24.)]
print('Conservative rectangular example: 18 x 33.4 x 3.68 mm, depth 18.60..22.28 mm.')
for cx in (-15.3, 15.3):
    left, right, low, high = cx - 9, cx + 9, 2.8, 36.2
    area = (X[None, :] >= left) & (X[None, :] <= right) & (Y[:, None] >= low) & (Y[:, None] <= high)
    worst_hits, worst_depth = 0, None
    for z in np.append(np.arange(18.6, 22.281, .1), 22.28):
        solid = section(top, z) | section(bottom, floor-z)
        hits = int((area & solid).sum())
        if hits > worst_hits:
            worst_hits, worst_depth = hits, z
    print(f'x={cx:+.1f}: maximum sampled shell intersection {worst_hits} points at depth {worst_depth if worst_depth is not None else "none"}')
    for sx, sy in supports:
        dx = max(left-sx, 0., sx-right)
        dy = max(low-sy, 0., sy-high)
        distance = math.hypot(dx, dy)
        # A support occupies local bottom z=1.0..6.2, i.e. front depth
        # 17.8..23.0 at this assumed 24.0 mm assembly depth.
        if distance < 2.4:
            print(f'  support ({sx:+.1f},{sy:.1f}) intersects the XY box by {2.4-distance:.2f} mm; depth ranges also overlap')
print('This result is for one placement, not proof that this module cannot fit elsewhere.')
print('SMA connector, header pins, actual 3D body, solder, fasteners, modified shell and physical assembly remain unchecked.')
