#!/usr/bin/env python3
"""Conservative sampled fit study for two assumed, inert module volumes only.

Each hypothetical body is 15 x 30 x 3 mm. The user supplied rough XY sizes;
3 mm height is an arbitrary study assumption, not a component specification.
No connector, nut, antenna, cable, fastener or RF electronics is modeled.
"""
from pathlib import Path
import runpy
import numpy as np

root=Path(__file__).resolve().parents[1]
env=runpy.run_path(str(root/'controle/controle-passing.py'))
X,Y,section,top,bottom=(env[k] for k in ('X','Y','section','top','bottom'))
scad=(root/'behuizing-vepando-concept.scad').read_text()
if 'printgaten_behuizing = [[-21, -2.5], [21, -2.5], [-4.5, 24], [4.5, 24]];' not in scad:
    raise SystemExit('Support positions changed; review this study.')
if 'steun_boven_z = 6.2;' not in scad:
    raise SystemExit('PCB support height changed; review this study.')
# Expand each assumed rectangular volume by 0.5 mm on all axes. This is a
# sampled, conservative approximation, not a tolerance proof for real parts.
expanded=[]
for cx in (-15.3,15.3):
    expanded.append((X[None,:]>=cx-8)&(X[None,:]<=cx+8)&(Y[:,None]>=4.0)&(Y[:,None]<=35.0))
worst=[0,0]
for depth in np.arange(18.1,22.101,.2):
    solid=section(top,depth)
    for floor in (23.75,24.,24.25):
        bottom_depth=floor-depth
        if 0 < bottom_depth < 14.5:solid |= section(bottom,bottom_depth)
    for i,area in enumerate(expanded):
        worst[i]=max(worst[i],int((area & solid).sum()))
if any(worst):raise SystemExit(f'Expanded boxes hit shell samples: {worst}')
print('Assumed volumes: 15 x 30 x 3 mm, centers x=-15.3/+15.3, y=19.5, depth=18.6..21.6 mm.')
print('No sampled shell intersects the volumes expanded by 0.5 mm in X, Y and depth.')
print('Carrier backside is assumed at depth 17.8 mm; the example leaves 0.8 mm above.')
print('No connector, antenna, nut, cable, actual module, physical assembly or 3D render has been checked.')
