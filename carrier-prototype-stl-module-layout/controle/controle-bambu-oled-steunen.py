#!/usr/bin/env python3
"""Check the Bambu OLED part bounds and non-printable flags, not a fit test."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('file', type=Path)
args = parser.parse_args()
ns = {'c': 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
with ZipFile(args.file) as z:
    assert z.testzip() is None
    model = ET.fromstring(z.read('3D/3dmodel.model'))
    config = ET.fromstring(z.read('Metadata/model_settings.config'))
    meshes = [ET.fromstring(z.read(name)) for name in z.namelist()
              if name.startswith('3D/Objects/') and name.endswith('.model')]
assert [item.get('printable') for item in model.findall('./c:build/c:item', ns)] == ['0', '0']
objects = {}
for doc in [model, *meshes]:
    for item in doc.findall('./c:resources/c:object', ns):
        assert item.get('id') not in objects
        objects[item.get('id')] = item
transforms = {}
for item in model.findall('.//c:component', ns):
    matrix = [float(n) for n in item.get('transform', '1 0 0 0 1 0 0 0 1 0 0 0').split()]
    assert len(matrix) == 12 and matrix[:9] == [1,0,0,0,1,0,0,0,1], matrix
    transforms[item.get('objectid')] = matrix[9:]
parts = {}
for part in config.findall('./object/part'):
    name = next((p.get('value') for p in part.findall('metadata') if p.get('key') == 'name'), '')
    if name.startswith(('OLED-steun ', 'OLED-pen ')):
        assert part.get('subtype') == 'normal_part'
        parts[name] = (objects[part.get('id')], transforms.get(part.get('id'), (0,0,0)))
assert len(parts) == 8
for i, (gx, gy) in enumerate([(-12.315, 3.389), (-12.315, 30.059), (11.815, 3.389), (11.815, 30.059)], 1):
    cx, cy = 160.4669323 + gx, 130.0 + gy
    for kind, diameter, z0, z1 in [('steun', 3.2, 1.0, 4.0), ('pen', 2.0, 3.9, 5.8)]:
        key = f'OLED-{kind} {i} {diameter:.1f} mm'
        item, translate = parts[key]
        verts = item.findall('./c:mesh/c:vertices/c:vertex', ns)
        xyz = [[float(v.get(k)) + translate[i] for v in verts] for i,k in enumerate(('x', 'y', 'z'))]
        got = [(min(axis), max(axis)) for axis in xyz]
        expected = [(cx-diameter/2, cx+diameter/2), (cy-diameter/2, cy+diameter/2), (z0, z1)]
        assert all(abs(a-b)<.00001 for pair, want in zip(got, expected) for a,b in zip(pair,want)), (key, got, expected)
        print(f'{key}: nominal bounds verified')
print('Both build items are non-printable. Mesh union, support strength and physical assembly remain unverified.')
