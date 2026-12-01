#!/usr/bin/env python3
"""Compare DIY 3MF TOP/BOTTOM meshes to the selected STL shell meshes.

This checks geometry after the stored print-plate transforms. It does not
establish how the halves align when closed. Requires NumPy and SciPy.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import runpy
import numpy as np
from scipy.spatial import cKDTree

root = Path(__file__).resolve().parents[1]
source = root/'referentie/ESP32-RF_DIY-PCB_enclosure.3mf'
if sha256(source.read_bytes()).hexdigest() != '48bcc209bfa2df9e937c245a72df44017c58e0870a2248ccf633fc5d6a3ec44a':
    raise SystemExit('3MF differs from the measured reference; repeat source comparison.')
e = runpy.run_path(str(root/'controle/controle-passing.py'))
vertices, find_shell = e['vertices'], e['find_shell']
ns = {'m':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02',
      'p':'http://schemas.microsoft.com/3dmanufacturing/production/2015/06'}
def apply(points, transform):
    vals = [float(x) for x in transform.split()]
    if len(vals) != 12:
        raise ValueError('Unexpected 3MF transform')
    return points @ np.array(vals[:9]).reshape((3,3)) + np.array(vals[9:])
with ZipFile(source) as package:
    build = ET.fromstring(package.read('3D/3dmodel.model'))
    assembly = next(o for o in build.findall('./m:resources/m:object',ns) if o.get('id')=='11')
    inst = next(i for i in build.findall('./m:build/m:item',ns) if i.get('objectid')=='11')
    source_meshes = ET.fromstring(package.read('3D/Objects/object_33.model'))
    for number, name, center, height in [('1','TOP',160.4669323,22.5),('2','BOTTOM',99.5330677,14.5)]:
        component = next(c for c in assembly.findall('./m:components/m:component',ns) if c.get('objectid')==number)
        mesh = next(o for o in source_meshes.findall('./m:resources/m:object',ns) if o.get('id')==number)
        points = np.array([[float(v.get(k)) for k in ('x','y','z')] for v in mesh.findall('.//m:vertex',ns)])
        faces = np.array([[int(t.get(k)) for k in ('v1','v2','v3')] for t in mesh.findall('.//m:triangle',ns)])
        points = apply(apply(points,component.get('transform')),inst.get('transform'))
        stl_faces = find_shell(center,height)
        indices = np.unique(stl_faces.reshape(-1))
        distance, nearest = cKDTree(vertices[indices]).query(points,k=1)
        if len(points)!=len(indices) or len(faces)!=len(stl_faces) or distance.max()>.00015:
            raise SystemExit(f'{name}: vertex or triangle mismatch')
        translated = indices[nearest][faces]
        a = Counter(tuple(sorted(row)) for row in translated)
        b = Counter(tuple(sorted(row)) for row in stl_faces)
        if a != b:
            raise SystemExit(f'{name}: face topology differs')
        print(f'{name}: {len(points)} vertices and {len(faces)} faces match; maximum rounded-vertex distance {distance.max():.5f} mm')
print('The original 3MF is arranged for printing; this comparison does not establish a closed-case alignment.')
