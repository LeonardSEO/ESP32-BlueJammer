#!/usr/bin/env python3
"""Illustrative USB-C overmold guard against the selected DIY shell.

Uses a specific manufacturer's C-to-C cable dimensions, a different
manufacturer's example receptacle centre height, and an ASSUMED DevKit
placement and 5.84 mm stack. It does not model a real plug/receptacle mating
profile, render the SCAD boolean, or establish fit of physical components.
Requires numpy and scipy, like controle-passing.py.
"""
from pathlib import Path
from functools import lru_cache
import json
import re
import runpy
import numpy as np

root=Path(__file__).resolve().parents[1]
board=(root/'carrier_doorsteek.kicad_pcb').read_text()
for ref,y in [('J1','102.1'),('J2','127.5')]:
    blocks=re.findall(r'(?ms)^\t\(footprint "CarrierLocal:DevKit_Passthrough_1x19"\n(.*?)^\t\)',board)
    found=[b for b in blocks if f'(property "Reference" "{ref}"' in b]
    if len(found)!=1 or f'(at 147.86 {y} -90)' not in found[0]:
        raise SystemExit(f'{ref} position changed; reassess assumed USB centre.')
scad=(root/'behuizing-vepando-concept.scad').read_text()
def array(name):
    m=re.search(rf'^{name}\s*=\s*(\[[^]]+\]);',scad,re.M)
    if not m:raise SystemExit('Missing '+name)
    return json.loads(m.group(1))
def scalar(name):
    m=re.search(rf'^{name}\s*=\s*([-\d.]+);',scad,re.M)
    if not m:raise SystemExit('Missing '+name)
    return float(m.group(1))
usb_min,usb_size=array('usb_min'),array('usb_maat')
if not np.allclose(usb_min,[130.5,102.8,1.5]) or not np.allclose(usb_size,[6.,14.,10.]):
    raise SystemExit('USB cut changed; reassess this illustrative example.')
if scalar('steun_boven_z')!=6.2 or scalar('samenstelling_bodem_diepte')!=24.:
    raise SystemExit('Mounting or shell-depth assumption changed.')
e=runpy.run_path(str(root/'controle/controle-passing.py'))
X,Y,section,top,bottom=(e[k] for k in ('X','Y','section','top','bottom'))
@lru_cache(maxsize=None)
def sec(which,depth):return section(top if which=='top' else bottom,depth)

# 1.6 mm carrier, provisional 24 mm floor and 6.2 mm support top.
# DevKit dimensions and 1.6 mm thickness are illustrative; stack = 3.30 +
# 2.54 mm and the Molex example port centre is 1.58 mm above its board.
carrier_front=24.0-6.2-1.6
stack=3.30+2.54
devboard_top=carrier_front-stack-1.6
port_depth=devboard_top-1.58
port_y=(102.1+127.5)/2-135
# Conservative housing guard: worst specified 12.2+/-0.2 by 6.4+/-0.2 mm,
# expanded by 0.5 mm in both transverse directions. Extend it to the assumed PCB edge; that is
# NOT an actual mated plug shape and may overlap the hypothetical receptacle.
x0,x1=-28.45,100.87-125

def study(name,y0,width,z0,height,guard_margin):
    half_y=(12.2+.2)/2+guard_margin
    half_z=(6.4+.2)/2+guard_margin
    area=(X[None,:]>=x0)&(X[None,:]<=x1)&(Y[:,None]>=port_y-half_y)&(Y[:,None]<=port_y+half_y)
    cut_xy=(X[None,:]>=130.5-160.4669323)&(X[None,:]<=136.5-160.4669323)&(Y[:,None]>=y0)&(Y[:,None]<=y0+width)
    ds=np.round(np.append(np.arange(port_depth-half_z,port_depth+half_z,.1),port_depth+half_z),4)
    th=bh=0
    for d in ds:
        shell=sec('top',float(d))
        removed=cut_xy if z0<=d<=z0+height else np.zeros_like(shell)
        th+=int((area & shell & ~removed).sum())
        for floor in (23.75,24.,24.25):
            dz=round(float(floor-d),4)
            if 0<dz<14.5:bh+=int((area & sec('bottom',dz)).sum())
    print(f'{name}: {th} remaining top-shell samples, {bh} bottom-shell samples in guard volume')
    return th,bh

old=study('Previous 12 x 9 mm cut, nominal cable',103.7-130,12.,1.5,9.,-.1)
new=study('Proposed 14 x 10 mm cut, maximum cable + 0.5 mm margin',102.8-130,14.,1.5,10.,.5)
y_edge=(14.-(12.2+.2+1.0))/2
z_clear=min(port_depth-(6.4+.2+1.)/2-1.5,11.5-port_depth-(6.4+.2+1.)/2)
print(f'Assumed port centre: y {port_y:.2f} mm, depth {port_depth:.2f} mm from front.')
print(f'Cut opening remainder around expanded guard: y {y_edge:.2f} mm per side; depth {z_clear:.2f} mm at narrow side.')
# Simple separation of the cutter from nominal carrier substrate and the two
# pass-through socket body projections; not a 3D assembly or structural check.
cut_y0=usb_min[1]-130
cut_y1=cut_y0+usb_size[1]
row_ys=[102.1-135,127.5-135]
row_gaps=[cut_y0-(row_ys[0]+1.27),(row_ys[1]-1.27)-cut_y1]
board_depth_gap=carrier_front-(usb_min[2]+usb_size[2])
if min(*row_gaps,board_depth_gap)<=0:raise SystemExit('Cut overlaps a nominal board/socket reservation.')
print(f'Cutter vs nominal socket bodies: {min(row_gaps):.2f} mm in Y; vs PCB front: {board_depth_gap:.2f} mm in depth.')
if old[0]==0 or new!=(0,0):raise SystemExit('Unexpected sampled result; reassess rather than claim this example.')
print('Analytic sampled subtraction only; no SCAD boolean or physical plug, PCB, case or fit was verified.')
