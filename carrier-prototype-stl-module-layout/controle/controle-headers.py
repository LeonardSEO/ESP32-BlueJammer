#!/usr/bin/env python3
"""Sample three provisional header envelopes, not actual connectors or cables."""
from pathlib import Path
import runpy
import numpy as np
root=Path(__file__).resolve().parents[1]
env=runpy.run_path(str(root/'controle/controle-passing.py'))
X,Y,section,top,bottom=(env[k] for k in ('X','Y','section','top','bottom'))
scad=(root/'behuizing-vepando-concept.scad').read_text()
if 'steun_boven_z = 6.2;' not in scad:raise SystemExit('PCB support height changed')
# Bounds assume 2.54 mm wide bodies around the pin rows; z height 8.5 mm.
# controle-netten.py checks that the actual PCB footprint positions agree.
boxes=[('J3',(-4.77,-2.23,-4.77,5.39)),('J4',(-11.27,-8.73,-4.87,.21)),('J5',(15.23,17.77,-5.17,2.45))]
for name,(x1,x2,y1,y2) in boxes:
    area=(X[None,:]>=x1-.5)&(X[None,:]<=x2+.5)&(Y[:,None]>=y1-.5)&(Y[:,None]<=y2+.5)
    maxhits=0
    for depth in np.arange(7.2,16.701,.2):
        solid=section(top,depth)
        for floor in (23.75,24.,24.25):
            bottom_depth=floor-depth
            if 0 < bottom_depth < 14.5:solid |= section(bottom,bottom_depth)
        maxhits=max(maxhits,int((area&solid).sum()))
    if maxhits:raise SystemExit(f'{name}: expanded envelope intersects {maxhits} shell samples')
    print(name,'assumed 8.5 mm high envelope + 0.5 mm margin: no sampled shell intersection')
print('No actual connector, mating plug, cable bend, physical assembly or OpenSCAD render was checked.')
