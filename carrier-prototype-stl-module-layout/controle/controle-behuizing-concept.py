#!/usr/bin/env python3
"""Sample the source STL at the proposed cutout and engraving locations.

This does NOT render OpenSCAD, test boolean geometry, or verify plug/assembly fit.
Requires numpy and scipy, like controle-passing.py.
"""
from pathlib import Path
import json
import re
import runpy
import numpy as np

root = Path(__file__).resolve().parents[1]
env = runpy.run_path(str(root/'controle/controle-passing.py'))
X, Y, section = env['X'], env['Y'], env['section']
top, bottom = env['top'], env['bottom']
s = (root/'behuizing-vepando-concept.scad').read_text()

def array(name):
    m = re.search(rf'^{name}\s*=\s*(\[[^]]+\]);', s, re.M)
    if not m:
        raise SystemExit('Missing '+name)
    return json.loads(m.group(1))
usb_min = array('usb_min'); usb_size = array('usb_maat')
if not np.allclose(usb_min,[130.5,102.8,1.5]) or not np.allclose(usb_size,[6,14,10]):
    raise SystemExit('USB cutter changed: revisit the sample locations.')
if not re.search(r'^graveer_diepte\s*=\s*0\.4\s*;',s,re.M):
    raise SystemExit('Engraving depth changed: revisit the sample locations.')

# Conservative bounding boxes around the proposed logo and text on the bottom face.
areas = {'logo':(-15,-12,15,-3),'name':(-15,0,15,4)}
for name,(x1,y1,x2,y2) in areas.items():
    selected = (X[None,:]>=x1)&(X[None,:]<=x2)&(Y[:,None]>=y1)&(Y[:,None]<=y2)
    for depth in (.1,.2,.4,.6,1.):
        n = int((selected & ~section(bottom,depth)).sum())
        if n:
            raise SystemExit(f'Bottom area {name} has {n} unfilled samples at depth {depth}')
    print(f'{name}: sampled enclosing rectangle lies in solid bottom material through 1.0 mm')

# Coordinate conversion for the top shell: STL coordinates to case-centred XY.
x1=usb_min[0]-160.4669323;x2=x1+usb_size[0]
y1=usb_min[1]-130;y2=y1+usb_size[1]
selected=(X[None,:]>=x1)&(X[None,:]<=x2)&(Y[:,None]>=y1)&(Y[:,None]<=y2)
for depth in (1.5,2.,4.,5.,8.,10.5,11.4):
    count=int((selected & section(top,depth)).sum())
    if not count:
        raise SystemExit(f'No sampled top-shell material in proposed cut at depth {depth}')
    print(f'USB cut: {count} shell samples at depth {depth:g} mm')
print('Geometry sampling only: OpenSCAD render, resulting mesh, text/font and physical fit are unverified.')
