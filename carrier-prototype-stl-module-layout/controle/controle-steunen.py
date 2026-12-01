#!/usr/bin/env python3
"""Sample the proposed case supports and pins; does not render their SCAD geometry."""
from pathlib import Path
import runpy
import re
import numpy as np

root = Path(__file__).resolve().parents[1]
env = runpy.run_path(str(root/'controle/controle-passing.py'))
X,Y,section,top,bottom = (env[k] for k in ('X','Y','section','top','bottom'))
s = (root/'behuizing-vepando-concept.scad').read_text()
for expr in ('steun_diameter = 4.8;', 'pen_diameter = 1.8;', 'steun_begin_z = 1.0;',
             'steun_boven_z = 6.2;', 'pen_hoogte = 1.75;',
             'printgaten_behuizing = [[-21, -2.5], [21, -2.5], [-4.5, 24], [4.5, 24]];'):
    if expr not in s:raise SystemExit('Support geometry changed; revisit sampling: '+expr)
holes=[(-21.,-2.5),(21.,-2.5),(-4.5,24.),(4.5,24.)]
areas=[]
for x,y in holes:
    body=(X[None,:]-x)**2+(Y[:,None]-y)**2 <= 2.4**2
    pin=(X[None,:]-x)**2+(Y[:,None]-y)**2 <= .9**2
    areas.append((body,pin))
floor = section(bottom,1.0)
for i,(body,_) in enumerate(areas,1):
    if (body & ~floor).any():raise SystemExit(f'Support {i} does not meet the sampled bottom at z=1 mm')
print('At z=1 mm all four supports overlap the bottom-shell material.')
violations=[]
bottom_overlap=0
# Existing material in the bottom shell is intentionally unioned with the posts.
# Contact with the opposite (top) shell would prevent assembly.
for z in np.arange(1.5,8.001,.2):
    existing_bottom=section(bottom,z)
    opposite=np.zeros_like(existing_bottom)
    for floor_depth in (23.75,24.0,24.25):
        top_depth = floor_depth-z
        if 0 < top_depth < 22.5:opposite |= section(top,top_depth)
    for i,(body,pin) in enumerate(areas,1):
        area = body if z < 6.2 else pin
        bottom_overlap += int((area & existing_bottom).sum())
        n = int((area & opposite).sum())
        if n:violations.append((round(float(z),2),i,n))
if violations:
    print('Sampled collisions with the opposite shell:',violations[:12]);raise SystemExit(1)
print(f'Intended overlap with existing bottom-shell material: {bottom_overlap} grid samples.')
print('No sampled support or pin overlap with the opposite shell at 0.1 mm XY / 0.2 mm Z steps.')
print('Not checked: rendered boolean mesh, printer tolerances, physical PCB retention and assembled components.')
