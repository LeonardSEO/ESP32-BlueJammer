#!/usr/bin/env python3
"""Build independent boolean STL/3MF review models from the regular DIY case.

Uses manifold3d and trimesh in a separate Python environment.  The 3MF borrows
Bambu settings from the user's saved working copy; it contains no sliced G-code.
Only nominal shape is checked: hardware, print tolerances and real assembly are
not established by this script.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.etree import ElementTree as ET
import hashlib, json
import numpy as np
import manifold3d as mf
import trimesh

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
SOURCE = ROOT / 'behuizing-vepando-BAMBU-concept-NIET-PRINTEN.3mf'
SETTINGS = ROOT / 'behuizing-vepando-Bambu-werkbasis.3mf'
BOARD = ROOT / 'PCB-pasmodel-doorsteek-1.6mm.stl'
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == '415c30d27d1dbc8e346a56a008a5b949193dac7082386198f6215feed9bbf68f', 'Geometry source changed.'
with ZipFile(SOURCE) as z:
    model = ET.fromstring(z.read('3D/3dmodel.model'))
    settings_model = ET.fromstring(z.read('Metadata/model_settings.config'))
    package_rels = z.read('_rels/.rels')
    content_types = z.read('[Content_Types].xml')
with ZipFile(SETTINGS) as z:
    project_settings = z.read('Metadata/project_settings.config')
    profile = json.loads(project_settings)
assert profile.get('printer_model') == 'Bambu Lab A1', 'Inspect saved profile before reusing it.'
NS = {'m':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
finished = []
original = []
hole_groups = []
operations = []
for group in settings_model.findall('object'):
    group_name = group.find("metadata[@key='name']").get('value')
    result = None
    hole_centres = []
    for part in group.findall('part'):
        obj = model.find(f"m:resources/m:object[@id='{part.get('id')}']", NS)
        vertices = np.array([[float(e.get(k)) for k in ('x','y','z')] for e in obj.findall('m:mesh/m:vertices/m:vertex',NS)], dtype=np.float32)
        triangles = np.array([[int(e.get(k)) for k in ('v1','v2','v3')] for e in obj.findall('m:mesh/m:triangles/m:triangle',NS)], dtype=np.uint32)
        part_mesh = mf.Manifold(mf.Mesh(vertices, triangles))
        assert part_mesh.status() == mf.Error.NoError
        name = part.find("metadata[@key='name']").get('value')
        if result is None:
            result = part_mesh
            original.append(part_mesh)
            continue
        # Replace the provisional locating pins with blind pilot holes. This
        # enables provisional screw retention instead of unsupported pins.
        if name.startswith(('OLED-pen', 'Centreerpen')):
            hole_centres.append((float((vertices[:,0].min()+vertices[:,0].max())/2),float((vertices[:,1].min()+vertices[:,1].max())/2)))
            continue
        overlap = (result ^ part_mesh).volume()
        assert overlap > 0.01, (name, 'part did not intersect the shell')
        before = result.volume()
        result = result + part_mesh if part.get('subtype') == 'normal_part' else result - part_mesh
        assert result.status() == mf.Error.NoError
        operations.append({'name':name,'mode':part.get('subtype'),'intersection_mm3':round(overlap,4),'volume_delta_mm3':round(result.volume()-before,4)})
    assert len(hole_centres) == 4
    z0,z1 = (1.50,4.05) if group_name.startswith('BOVEN') else (3.20,6.25)
    for x,y in hole_centres:
        tool = mf.Manifold.cylinder(z1-z0, .8, circular_segments=48).translate((x,y,z0))
        assert (result ^ tool).volume() > 4.9
        result = result - tool
    assert result.status() == mf.Error.NoError and len(result.decompose()) == 1
    finished.append(result)
    hole_groups.append(hole_centres)

def closed_bottom(solid, depth=23.96):
    # Assumed nominal shell registration derived from the source STL.
    return solid.transform([[-1,0,0,260.],[0,1,0,0],[0,0,-1,depth]])

def make_mesh(solid):
    data = solid.to_mesh()
    return trimesh.Trimesh(vertices=np.array(data.vert_properties[:,:3]), faces=np.array(data.tri_verts), process=False)

top, bottom = finished
bottom_closed = closed_bottom(bottom)
tri_board = trimesh.load(str(BOARD), process=True)
assert tri_board.is_watertight and tri_board.is_winding_consistent
board = mf.Manifold(mf.Mesh(np.asarray(tri_board.vertices,dtype=np.float32),np.asarray(tri_board.faces,dtype=np.uint32)))
assert board.status() == mf.Error.NoError
# KiCad exported Y is mirrored; the front surface is 23.96 - 6.2 - 1.6.
board = board.transform([[1,0,0,35.4669323],[0,-1,0,-5],[0,0,1,16.16]])
metrics = {
    'shell_intersection_mm3': (top ^ bottom_closed).volume(),
    'original_shell_intersection_mm3': (original[0] ^ closed_bottom(original[1])).volume(),
    'bare_board_vs_top_mm3': (board ^ top).volume(),
    'bare_board_vs_bottom_mm3': (board ^ bottom_closed).volume(),
}
usb_guard = mf.Manifold.cube((4.32,13.4,7.6)).translate((132.0169323,103.1,3.34))
metrics['example_usb_envelope_vs_top_mm3'] = (usb_guard ^ top).volume()
metrics['example_usb_envelope_vs_bottom_mm3'] = (usb_guard ^ bottom_closed).volume()
for side in (-1,1):
    x = 160.4669323 + 15.3*side
    coax = mf.Manifold.cylinder(5,3.175,circular_segments=64).transform([[1,0,0,x],[0,0,-1,168.5],[0,1,0,18.]])
    metrics[f'coax_{side}_guard_vs_top_mm3'] = (coax ^ top).volume()
    metrics[f'coax_{side}_guard_vs_bottom_mm3'] = (coax ^ bottom_closed).volume()
for group_index, (solid, centres) in enumerate(zip(finished,hole_groups)):
    z0,z1=(1.52,4.02) if group_index == 0 else (3.22,6.22)
    for i,(x,y) in enumerate(centres,1):
        probe=mf.Manifold.cylinder(z1-z0,.7,circular_segments=48).translate((x,y,z0))
        metrics[f'pilot_{group_index}_{i}_obstruction_mm3']=(solid ^ probe).volume()
        # A 4 x 1.6 mm generic head envelope is only checked against the
        # opposite shell and the bare board, not actual installed hardware.
        if group_index==0:
            head=mf.Manifold.cylinder(1.6,2.,circular_segments=48).translate((x,y,5.6))
            metrics[f'oled_head_{i}_vs_bottom_mm3']=(head ^ bottom_closed).volume()
        else:
            head=mf.Manifold.cylinder(1.6,2.,circular_segments=48).translate((260-x,y,14.56))
            metrics[f'pcb_head_{i}_vs_top_mm3']=(head ^ top).volume()
        metrics[f'head_{group_index}_{i}_vs_board_mm3']=(head ^ board).volume()
for key,value in metrics.items():
    if key not in ('shell_intersection_mm3','original_shell_intersection_mm3'):
        assert abs(value) < .00001, (key, value)
assert abs(metrics['shell_intersection_mm3']-metrics['original_shell_intersection_mm3']) < .00001

meshes=[]
for name,solid in zip(('boven','onder'), finished):
    mesh=make_mesh(solid)
    assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume>0
    path=OUT / f'Vepando-DIY-{name}-REVIEW.stl'
    if path.exists(): raise SystemExit(f'Refusing to overwrite {path}')
    mesh.export(str(path), file_type='stl')
    check=trimesh.load(str(path),process=True)
    assert check.is_watertight and check.is_winding_consistent
    assert abs(check.volume-mesh.volume)<.1 and np.allclose(check.bounds,mesh.bounds,atol=.0001)
    meshes.append(mesh)
    print(name,'bounds',np.round(mesh.bounds,4).tolist(),'triangles',len(mesh.faces),'volume',round(mesh.volume,3))

# An actual single-material mesh per shell, with no Bambu negative volumes.
core='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
ET.register_namespace('',core)
q=lambda x:'{%s}%s'%(core,x)
root=ET.Element(q('model'),{'unit':'millimeter','{http://www.w3.org/XML/1998/namespace}lang':'en-US'})
ET.SubElement(root,q('metadata'),{'name':'Application'}).text='BambuStudio-02.09.01.70'
ET.SubElement(root,q('metadata'),{'name':'BambuStudio:3mfVersion'}).text='1'
ET.SubElement(root,q('metadata'),{'name':'Title'}).text='Vepando DIY - geometrie voor beoordeling'
resources=ET.SubElement(root,q('resources'))
for i,mesh in enumerate(meshes,1):
    obj=ET.SubElement(resources,q('object'),{'id':str(i),'type':'model'})
    geo=ET.SubElement(obj,q('mesh'));vs=ET.SubElement(geo,q('vertices'));ts=ET.SubElement(geo,q('triangles'))
    for x,y,z in mesh.vertices: ET.SubElement(vs,q('vertex'),{'x':f'{x:.7f}','y':f'{y:.7f}','z':f'{z:.7f}'})
    for a,b,c in mesh.faces: ET.SubElement(ts,q('triangle'),{'v1':str(a),'v2':str(b),'v3':str(c)})
for i in (1,2):
    obj=ET.SubElement(resources,q('object'),{'id':str(i+2),'type':'model'})
    ET.SubElement(ET.SubElement(obj,q('components')),q('component'),{'objectid':str(i)})
build=ET.SubElement(root,q('build'))
for i in (3,4):ET.SubElement(build,q('item'),{'objectid':str(i),'printable':'1'})
config=ET.Element('config')
for i,name in enumerate(('BOVEN review - OLED steunen','ONDER review - PCB steunen'),1):
    obj=ET.SubElement(config,'object',{'id':str(i+2)})
    ET.SubElement(obj,'metadata',{'key':'name','value':name})
    ET.SubElement(obj,'metadata',{'key':'extruder','value':'1'})
    part=ET.SubElement(obj,'part',{'id':str(i),'subtype':'normal_part'})
    ET.SubElement(part,'metadata',{'key':'name','value':name})
output=OUT/'Vepando-DIY-Bambu-REVIEW.3mf'
if output.exists(): raise SystemExit(f'Refusing to overwrite {output}')
with ZipFile(output,'w',ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml',content_types)
    z.writestr('_rels/.rels',package_rels)
    z.writestr('3D/3dmodel.model',ET.tostring(root,encoding='utf-8',xml_declaration=True))
    z.writestr('Metadata/model_settings.config',ET.tostring(config,encoding='utf-8',xml_declaration=True))
    z.writestr('Metadata/project_settings.config',project_settings)
with ZipFile(output) as z:
    assert z.testzip() is None
    assert all(not x.endswith(('.gcode','.gcode.3mf')) for x in z.namelist())
report={'closure_depth_mm':23.96,'metrics':metrics,'pilot_diameter_mm':1.6,'operations':operations,
        'printer_model_from_saved_workbasis':profile.get('printer_model'),'nozzle_mm':profile.get('nozzle_diameter'),
        'source_3mf_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'source_settings_3mf_sha256':hashlib.sha256(SETTINGS.read_bytes()).hexdigest(),
        'outputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [output,OUT/'Vepando-DIY-boven-REVIEW.stl',OUT/'Vepando-DIY-onder-REVIEW.stl']}}
(OUT/'meetresultaten-review.json').write_text(json.dumps(report,indent=2)+'\n')
print('Review files written. The model tests do not establish physical fit or printability.')
print(json.dumps(metrics,indent=2))
