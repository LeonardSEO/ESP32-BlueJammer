#!/usr/bin/env python3
"""Sample collisions between the two original DIY shell meshes.

The shell alignment is an assumption, not a closed assembly or a fit test of
the modified SCAD. Zero sampled overlap does not prove contact or clearance.
Uses the STL hash and section implementation in controle-passing.py and needs
NumPy and SciPy. A complete run holds roughly 250 MB of raster data in memory.
"""
from pathlib import Path
import runpy
import numpy as np

root = Path(__file__).resolve().parents[1]
e = runpy.run_path(str(root / 'controle/controle-passing.py'))
section, top, bottom = (e[k] for k in ('section', 'top', 'bottom'))

# Each shell should be a closed two-manifold by edge incidence. This does not
# check orientation, self-intersections, or the mating alignment.
for name, centre, height in [('TOP', 160.4669, 22.5), ('BOTTOM', 99.5331, 14.5)]:
    faces = e['find_shell'](centre, height)
    edges = np.sort(np.concatenate((faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]])), axis=1)
    _, counts = np.unique(edges, axis=0, return_counts=True)
    if np.any(counts != 2):
        raise SystemExit(f'{name} has boundary or non-manifold edges; reassess section results.')
    print(f'{name}: all mesh edges are shared by exactly two triangles')

# Top is at front depth z; the mirrored bottom has local depth floor-z.
# For the four floor depths below, no overlap is possible outside top depth
# 9.25..22.5, given the bottom's 0..14.5 and top's 0..22.5 mm bounds.
# Half-step Z samples avoid evaluating exactly on many coplanar STL faces.
step = .05
top_slices = {i: section(top, (i + .5) * step) for i in range(185, 450)}
bottom_slices = {j: section(bottom, (j + .5) * step) for j in range(290)}
print('Assumed floor | overlapping samples | approximate sampled volume | top-depth range')
for n in (475, 480, 483, 485):
    floor = n * step
    count = 0
    depths = []
    for i, a in top_slices.items():
        j = n - i - 1
        if j not in bottom_slices:
            continue
        hits = int((a & bottom_slices[j]).sum())
        if hits:
            count += hits
            depths.append((i + .5) * step)
    volume = count * .1 * .1 * step
    span = f'{min(depths):.3f}–{max(depths):.3f} mm' if depths else 'none sampled'
    print(f'{floor:5.2f} mm    | {count:8d}            | {volume:7.3f} mm³                 | {span}')
    if n == 480 and count:
        raise SystemExit('The assumed nominal 24.0 mm assembly now shows sampled shell overlap.')
print('XY step 0.1 mm, depth step 0.05 mm. Source shell-to-shell only; contact, real closure,')
print('print tolerances, modified-case booleans and the assembled parts are not verified.')
