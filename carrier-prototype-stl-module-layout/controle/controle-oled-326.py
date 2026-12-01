#!/usr/bin/env python3
"""Illustrative Adafruit #326 OLED alignment and header-envelope study.

Uses the original selected DIY STL, a conservative simplified PCB outline,
nominal dimensions and assumed shell/board depth. This is not a full assembled
fit check and does not model the display plug, cable, fixtures or real parts.
Requires NumPy and SciPy.
"""
from pathlib import Path
import math
import re
import runpy
import numpy as np
from scipy.ndimage import distance_transform_edt, find_objects, label

root = Path(__file__).resolve().parents[1]
board = (root/'carrier_prototype.kicad_pcb').read_text()
blocks = re.findall(r'(?ms)^\t\(footprint "Connector_PinHeader_2.54mm:PinHeader_1x0[234]_P2.54mm_Vertical"\n(.*?)^\t\)', board)
positions = {}
for block in blocks:
    ref = re.search(r'\(property "Reference" "(J[345])"', block)
    at = re.search(r'\(at\s+([-\d.]+)\s+([-\d.]+)(?:\s+([-\d.]+))?\)', block)
    if ref and at:
        positions[ref.group(1)] = (float(at[1]),float(at[2]),float(at[3] or 0))
if positions != {'J3':(121.5,131.5,0.),'J4':(115.,131.4,0.),'J5':(141.5,131.1,0.)}:
    raise SystemExit(f'Header placement changed: {positions}. Reassess OLED geometry.')
e=runpy.run_path(str(root/'controle/controle-passing.py'))
X,Y,top,bottom,section=(e[k] for k in ('X','Y','top','bottom','section'))
# STL opening at depth 1.5 mm; active area centered on it by assumption.
solid=section(top,1.5); regions,_=label(~solid)
ix,iy=int(np.argmin(abs(X+.25))),int(np.argmin(abs(Y-20.25)))
idx=regions[iy,ix]
if not idx:raise SystemExit('Expected OLED window is missing')
yy,xx=find_objects(regions)[idx-1]
if yy.start==0 or xx.start==0 or yy.stop==len(Y) or xx.stop==len(X):raise SystemExit('Window geometry ambiguous')
window=((xx.stop-xx.start)*.1,(yy.stop-yy.start)*.1)
centre=((X[xx.start]+X[xx.stop-1])/2,(Y[yy.start]+Y[yy.stop-1])/2)
if math.dist(centre,(-.25,20.25))>.11:raise SystemExit(f'Unexpected window center {centre}')
active=(21.744,10.864)
print(f'Window about {window[0]:.2f} x {window[1]:.2f} mm, active image {active[0]:.3f} x {active[1]:.3f} mm')
print(f'Nominal centered per-side margin {(window[0]-active[0])/2:.3f} x {(window[1]-active[1])/2:.3f} mm')
if any(a>=w for a,w in zip(active,window)):raise SystemExit('Active area exceeds window')
# Adafruit CAD board outer bounds 29.21 x 31.75 mm. These three
# rectangles conservatively cover the main board and its two mounting ears;
# they deliberately ignore corner rounding, cables and other 3D parts.
rects=[(-14.855,14.355,5.929,32.599),(-14.855,-9.775,.849,5.929),(9.275,14.355,.849,5.929)]
headers={'J3':(-4.77,-2.23,-4.77,5.39),'J4':(-11.27,-8.73,-4.87,.21),'J5':(15.23,17.77,-5.17,2.45)}
for name,(x1,x2,y1,y2) in headers.items():
    ds=[]
    for ax,bx,ay,by in rects:
        dx=max(ax-x2,x1-bx,0.);dy=max(ay-y2,y1-by,0.)
        ds.append(math.hypot(dx,dy))
    gap=min(ds)
    print(f'{name} vs simplified OLED board outline: nominal planar gap {gap:.3f} mm')
    if gap < .5:raise SystemExit(f'{name} clearance below assumed 0.5 mm')
area=np.zeros((len(Y),len(X)),dtype=bool)
for x1,x2,y1,y2 in rects:
    area |= (X[None,:]>=x1-.5)&(X[None,:]<=x2+.5)&(Y[:,None]>=y1-.5)&(Y[:,None]<=y2+.5)
minimum=float('inf')
for depth in np.arange(2.2,8.401,.2):
    shell=section(top,depth)
    for floor in (23.75,24.,24.25):
        back=floor-depth
        if 0<back<14.5:shell |= section(bottom,back)
    if (area&shell).any():raise SystemExit(f'OLED board + 0.5 mm XY intersects shell at {depth:.2f} mm')
    minimum=min(minimum,float((distance_transform_edt(~shell)*.1)[area].min()))
print(f'No sampled original-shell intersection for OLED envelope + 0.5 mm XY; extra XY distance {minimum:.2f} mm')
print('Assumes display front depth 2.2 mm and overall thickness 6.2 mm; no cap, plugs, components or closed assembly tested.')
