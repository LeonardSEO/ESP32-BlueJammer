#!/usr/bin/env python3
"""Search a limited set of positions for a conservative module example.

This uses the original DIY shells, fixed conceptual supports and a rectangular
18 x 33.4 x 3.68 mm box. It does not model SMA, pins, tolerances, physical
assembly or the real irregular module. Requires NumPy and SciPy.
"""
from pathlib import Path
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
shape = (len(Y), len(X))

# The support cylinders span front-depth 17.8..23.0 at the nominal assembly
# depth. They overlap the entire example depth range used below.
supports = np.zeros(shape, dtype=bool)
for sx, sy in [(-21, -2.5), (21, -2.5), (-4.5, 24), (4.5, 24)]:
    supports |= (X[None, :] - sx) ** 2 + (Y[:, None] - sy) ** 2 <= 2.4 ** 2

def integral(mask):
    return np.pad(mask.astype(np.int64), ((1, 0), (1, 0))).cumsum(0).cumsum(1)

def hits(integral_image, cx, cy, margin):
    x1 = np.searchsorted(X, cx - 9 - margin - 1e-7)
    x2 = np.searchsorted(X, cx + 9 + margin + 1e-7, side='right')
    y1 = np.searchsorted(Y, cy - 16.7 - margin - 1e-7)
    y2 = np.searchsorted(Y, cy + 16.7 + margin + 1e-7, side='right')
    if x1 == 0 or y1 == 0 or x2 == len(X) or y2 == len(Y):
        return 10**8
    return int(integral_image[y2, x2] + integral_image[y1, x1]
               - integral_image[y1, x2] - integral_image[y2, x1])

support_integral = integral(supports)
for margin in (0., .1):
    # A hypothetical flat body is at front-depth 18.30..21.98 mm. Margin is
    # applied in X, Y and depth. The actual component placement is unknown.
    z1, z2 = 18.3-margin, 21.98+margin
    shell = np.zeros(shape, dtype=bool)
    for z in np.append(np.arange(z1, z2, .1), z2):
        shell |= section(top, z) | section(bottom, 24-z)
    shell_integral = integral(shell)
    for sign in (-1, 1):
        shell_free = combined_free = 0
        nearest = None
        # Candidate centers: 14.0..20.0 mm from center, y 11.0..21.0 mm.
        # Each side is searched independently, in one axis-aligned orientation.
        for x_abs in np.arange(14, 20.001, .1):
            x = sign*x_abs
            for y in np.arange(11, 21.001, .1):
                if hits(shell_integral, x, y, margin):
                    continue
                shell_free += 1
                if hits(support_integral, x, y, margin):
                    continue
                combined_free += 1
                distance = float(np.hypot(x_abs-15.3, y-19.5))
                if nearest is None or distance < nearest[0]:
                    nearest = (distance, float(x), float(y))
        print(f'margin={margin:.1f} mm, side={sign:+d}: '
              f'{shell_free} shell-free centers; {combined_free} also clear the conceptual supports; '
              f'nearest={nearest}')
print('Only the sampled ranges, orientation, closure, depth and simplified solid box were considered.')
print('The real connector, header pins, solder, other parts, printed case and other positions remain untested.')
