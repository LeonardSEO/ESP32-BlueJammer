#!/usr/bin/env python3
"""Scale only the Z coordinate of a KiCad bare-board STL from 1.51 to 1.60 mm.

Input is the recorded KiCad --board-only export. This does not model mounted
parts, via holes, printer shrinkage, cable clearance or an assembled case.
"""
from pathlib import Path
import math
import re
root=Path(__file__).resolve().parents[1]
source=root/'controle/PCB-doorsteek-kicad-1.51mm.stl'
out=root/'PCB-pasmodel-doorsteek-1.6mm.stl'
vertices=[tuple(map(float,v)) for v in re.findall(
    r'(?m)^\s*vertex\s+([-+\d.eE]+)\s+([-+\d.eE]+)\s+([-+\d.eE]+)',source.read_text())]
if not vertices or len(vertices)%3:raise SystemExit('Not a valid ASCII triangle STL.')
zmin=min(v[2] for v in vertices);zmax=max(v[2] for v in vertices)
if abs(zmin)>1e-6 or abs(zmax-1.51)>.001:raise SystemExit(f'Unexpected source thickness: {zmin}, {zmax}')
lines=['solid PCB_doorsteek_fit_coupon_1p6mm']
for i in range(0,len(vertices),3):
    p=[(x,y,z*1.6/zmax) for x,y,z in vertices[i:i+3]]
    u=[p[1][k]-p[0][k] for k in range(3)];v=[p[2][k]-p[0][k] for k in range(3)]
    normal=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
    length=math.sqrt(sum(n*n for n in normal))
    if length==0:raise SystemExit(f'Degenerate source triangle {i//3}')
    n=tuple(x/length for x in normal)
    lines.append(' facet normal '+' '.join(f'{x:.10g}' for x in n))
    lines.append('  outer loop')
    for q in p:lines.append('   vertex '+' '.join(f'{x:.10g}' for x in q))
    lines.extend(['  endloop',' endfacet'])
lines.append('endsolid PCB_doorsteek_fit_coupon_1p6mm')
out.write_text('\n'.join(lines)+'\n')
print(f'Wrote {out.name}: {len(vertices)//3} triangles, only Z scaled 1.51 to 1.60 mm.')
