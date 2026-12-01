#!/usr/bin/env python3
"""Sample original and proposed two coax pass-throughs, with no RF circuit model.

This evaluates approximate cylinders and STL section samples. It does NOT run
OpenSCAD, test the printed opening or establish that a chosen module fits.
"""
from pathlib import Path
import runpy
import numpy as np

root = Path(__file__).resolve().parents[1]
env = runpy.run_path(str(root/'controle/controle-passing.py'))
X,Y,section,top,bottom = (env[k] for k in ('X','Y','section','top','bottom'))
s = (root/'behuizing-vepando-concept.scad').read_text()
for expr in ('antenne_diameter = 7.5;', 'antenne_x_afstand = 15.3;',
             'antenne_voordiepte = 18.0;', 'samenstelling_bodem_diepte = 24.0;'):
    if expr not in s:raise SystemExit('Cutout parameters changed; revisit sampling: '+expr)
rows=np.where((Y>=33.6)&(Y<=37.2))[0]
centers=(-15.3,15.3); radius=6.35/2;cut=7.5/2
before=np.zeros(2,dtype=int);after=np.zeros(2,dtype=int)
for depth in np.arange(14.9,21.101,.1):
    t=section(top,depth)
    for floor in (23.75,24.,24.25):
        bottom_depth=floor-depth
        b=section(bottom,bottom_depth)
        for i,x in enumerate(centers):
            target=(X-x)**2+(depth-18.)**2 <= radius**2
            if not target.any():continue
            original=(t[rows,:] | b[rows,:]) & target[None,:]
            top_cut=(X-x)**2+(depth-18.)**2 <= cut**2
            bottom_cut=(X-x)**2+(bottom_depth-6.)**2 <= cut**2
            proposed=((t[rows,:] & ~top_cut[None,:]) | (b[rows,:] & ~bottom_cut[None,:])) & target[None,:]
            before[i]+=int(original.sum());after[i]+=int(proposed.sum())
print('For two ideal 6.35 mm diameter test cylinders, original sampled intersections:',before.tolist())
print('After analytically applying the provisional cut cylinders:',after.tolist())
if any(after):raise SystemExit('The approximate test cylinder still hits sampled shell material.')
print('Assumes axis depth 18 mm and closure depth 24.0 +/- 0.25 mm; XY and depth step 0.1 mm.')
print('Test cylinders represent only clearance, not real connectors, nuts, modules, cables or the rendered SCAD mesh.')
