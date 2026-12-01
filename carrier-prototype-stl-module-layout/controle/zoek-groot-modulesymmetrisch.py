#!/usr/bin/env python3
"""Search simplified, inert module-body pairs; never a complete fit proof.

No active RF, controller wiring, module pins, SMA solids, fasteners, or real
module shape are modelled. The analytic cutout approximation is not a render.
Requires NumPy and SciPy.
"""
from pathlib import Path
import math
import numpy as np

root = Path(__file__).resolve().parents[1]
scad = (root / 'behuizing-vepando-concept.scad').read_text()
for setting in ('steun_diameter = 4.8;', 'steun_begin_z = 1.0;', 'steun_boven_z = 6.2;',
                'samenstelling_bodem_diepte = 24.0;', 'antenne_voordiepte = 18.0;',
                'antenne_x_afstand = 15.3;', 'antenne_diameter = 7.5;',
                'printgaten_behuizing = [[-21, -2.5], [21, -2.5], [-4.5, 24], [4.5, 24]];'):
    if setting not in scad:
        raise SystemExit('Concept assumption changed: ' + setting)
source = root / 'controle/controle-passing.py'
env = {'__file__': str(source), '__name__': '_case_geometry'}
exec(compile(source.read_text().split('# Read the actual rectangle and guard', 1)[0], str(source), 'exec'), env)
X, Y, top, bottom, section = (env[k] for k in ('X', 'Y', 'top', 'bottom', 'section'))
shape = (len(Y), len(X))
floor, margin = 23.96, .1
original, concept = np.zeros(shape, bool), np.zeros(shape, bool)

def coax_cut(z, axis_depth):
    result = np.zeros(shape, bool)
    r2 = 3.75**2 - (z-axis_depth)**2
    if r2 > 0:
        for cx in (-15.3, 15.3):
            result |= ((X[None,:] - cx)**2 <= r2) & (Y[:,None] >= 33.5) & (Y[:,None] <= 38.5)
    return result

# Each rectangular example measures 18 x 33.4 x 3.68 mm. The assumed
# front-depth 18.30..21.98 is expanded by 0.1 mm in all directions.
for z in np.append(np.arange(18.3-margin, 21.98+margin, .1), 21.98+margin):
    front, back = section(top, float(z)), section(bottom, float(floor-z))
    original |= front | back
    # SCAD uses bottom-local Z=24-18=6; at floor 23.96 this axis is 17.96.
    concept |= (front & ~coax_cut(z, 18.0)) | (back & ~coax_cut(z, floor-6.0))

supports = np.zeros(shape, bool)
for x, y in [(-21,-2.5), (21,-2.5), (-4.5,24), (4.5,24)]:
    supports |= (X[None,:]-x)**2 + (Y[:,None]-y)**2 <= 2.4**2

def integral(mask):
    return np.pad(mask.astype(np.int64), ((1,0),(1,0))).cumsum(0).cumsum(1)

def hits(image, x, y):
    i = np.searchsorted(X, x-9-margin-1e-7)
    j = np.searchsorted(X, x+9+margin+1e-7, side='right')
    k = np.searchsorted(Y, y-16.7-margin-1e-7)
    l = np.searchsorted(Y, y+16.7+margin+1e-7, side='right')
    if i <= 0 or j >= len(X) or k <= 0 or l >= len(Y):
        return 10**8
    return int(image[l,j] + image[k,i] - image[k,j] - image[l,i])

support_image = integral(supports)
for name, shell in [('original shells', original), ('analytical coax cuts', concept)]:
    shell_image = integral(shell)
    candidates, with_supports = [], []
    for x in np.arange(11.9, 19.601, .1):
        for y in np.arange(-18., 21.001, .1):
            if any(hits(shell_image, sign*x, y) for sign in (-1, 1)):
                continue
            candidates.append((float(x), float(y)))
            if not any(hits(support_image, sign*x, y) for sign in (-1, 1)):
                with_supports.append((float(x), float(y)))
    print(f'{name}: {len(candidates)} body-only symmetric pairs; {len(with_supports)} also clear existing supports')
    if candidates:
        closest = min(candidates, key=lambda a: math.hypot(a[0]-15.3, a[1]-19.5))
        max_x, max_y = max(x for x,y in candidates), max(y for x,y in candidates)
        print(f'  max |x|={max_x:.1f} mm, max y={max_y:.1f} mm, nearest original position=({closest[0]:.1f},{closest[1]:.1f}) mm')
        print(f'  assuming straight 9.6 mm SMA extension: farthest tip y={max_y+16.7+9.6:.2f} mm vs outer wall y=37.25 mm')

back_of_carrier = floor - 6.2
floor_inside = floor - 1.46
print(f'Assumed distance from carrier back to inside bottom: {floor_inside-back_of_carrier:.2f} mm')
print('Manufacturer example shows 12.8 mm total side-view extent including projecting items; only the 3.68 mm body was searched.')
print('XY and Z steps 0.1 mm; symmetry and orientation fixed. No mating connector, solder, physical parts, retention or final case checked.')
