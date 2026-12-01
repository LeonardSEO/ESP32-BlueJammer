#!/usr/bin/env python3
"""Build a NON-PRINTABLE Bambu Studio 3MF concept from the selected DIY STL.

The 3MF uses Bambu-specific negative volumes; generic 3MF/STL exports can
misinterpret them. It is not a mesh boolean, a confirmed fit, or a print file.
Default output has both build items disabled for printing. A separate enabled
copy may be requested for isolated, non-printing slicer tests only.
Requires existing NumPy, SciPy, OpenCV, and Pillow; original files are read-only.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.etree import ElementTree as ET
from collections import Counter
from hashlib import sha256
import argparse, ast, json, re, struct
import cv2
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path(__file__).resolve().parents[1]
source_stl = root / 'referentie/ESP32-RF_DIY-PCB_enclosure.stl'
source_3mf = root / 'referentie/ESP32-RF_DIY-PCB_enclosure.3mf'
scad_logo = root / 'branding/vepando-logo.scad'
assert sha256(source_stl.read_bytes()).hexdigest() == 'a9c22a854e6f68869058547cc4ca6112acfbfb29c95de714dcb602a6f42c2b6a'
assert sha256(source_3mf.read_bytes()).hexdigest() == '48bcc209bfa2df9e937c245a72df44017c58e0870a2248ccf633fc5d6a3ec44a'

arg=argparse.ArgumentParser(description=__doc__)
outputs=arg.add_mutually_exclusive_group()
outputs.add_argument('--test-output',type=Path,help='write an enabled test copy; never use its settings for printing')
outputs.add_argument('--concept-output',type=Path,help='write a non-printable concept copy into /tmp for verification')
args=arg.parse_args()
if args.test_output or args.concept_output:
    out=(args.test_output or args.concept_output).resolve()
    assert str(out).startswith('/private/tmp/') or str(out).startswith('/tmp/'), 'Temporary copy must be in /tmp.'
    printable=bool(args.test_output)
else:
    out=root/'behuizing-vepando-BAMBU-concept-NIET-PRINTEN.3mf'
    printable=False
assert not out.exists(),f'Refusing to overwrite {out}'

with source_stl.open('rb') as f:
    f.read(80)
    count=struct.unpack('<I',f.read(4))[0]
dt=np.dtype([('normal','<f4',(3,)),('vertices','<f4',(3,3)),('attr','<u2')])
a=np.fromfile(source_stl,dtype=dt,offset=84,count=count)
verts,inverse=np.unique(np.round(a['vertices'].reshape(-1,3).astype(float),4),axis=0,return_inverse=True)
triangles=inverse.reshape(-1,3)
r=np.concatenate((triangles[:,0],triangles[:,1],triangles[:,2]))
c=np.concatenate((triangles[:,1],triangles[:,2],triangles[:,0]))
graph=coo_matrix((np.ones(len(r),dtype=np.int8),(r,c)),shape=(len(verts),len(verts))).tocsr()
_,labels=connected_components(graph,directed=False)
def shell(center,height):
    matches=[]
    for component in np.unique(labels):
        pts=verts[labels==component];low,high=pts.min(axis=0),pts.max(axis=0)
        if abs((low[0]+high[0])/2-center)<.02 and abs((high-low)[2]-height)<.02 and abs((high-low)[0]-56.9)<.02:
            matches.append(component)
    assert len(matches)==1,(center,matches)
    faces=triangles[labels[triangles[:,0]]==matches[0]]
    indices=np.unique(faces)
    relabel=np.full(len(verts),-1,dtype=np.int32);relabel[indices]=np.arange(len(indices))
    return verts[indices],relabel[faces]

def check_mesh(vertices,faces,name):
    edges=Counter();direction=Counter()
    for a,b,c in faces:
        assert len({int(a),int(b),int(c)})==3,name
        for x,y in ((a,b),(b,c),(c,a)):
            key=tuple(sorted((int(x),int(y))))
            edges[key]+=1;direction[key]+=1 if int(x)<int(y) else -1
    bad=sum(1 for k,n in edges.items() if n!=2 or direction[k]!=0)
    assert not bad,(name,'non-manifold or inconsistent edges',bad)

def box(low,high):
    x0,y0,z0=low;x1,y1,z1=high
    v=np.array([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),
                (x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],float)
    f=np.array([(0,2,1),(0,3,2),(4,5,6),(4,6,7),(0,1,5),(0,5,4),
                (1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)],int)
    return v,f

def cylinder(x,y,z,radius,length,steps=48,axis='z'):
    # z-axis cylinder; the optional +90-degree X rotation produces axis -Y.
    v=[]
    for height in (0.,length):
        for i in range(steps):
            t=2*np.pi*i/steps;dx=radius*np.cos(t);dy=radius*np.sin(t)
            if axis=='z':v.append((x+dx,y+dy,z+height))
            elif axis=='-y':v.append((x+dx,y-height,z+dy))
            else:raise ValueError(axis)
    v.extend([(x,y,z),(x,y,z+length) if axis=='z' else (x,y-length,z)])
    f=[];b=2*steps;t=b+1
    for i in range(steps):
        j=(i+1)%steps
        f.extend([(i,j,steps+j),(i,steps+j,steps+i),(b,j,i),(t,steps+i,steps+j)])
    return np.array(v),np.array(f)

def logo_mask(res=.05):
    source=scad_logo.read_text()
    polygons=[]
    for m in re.finditer(r'polygon\(points\s*=\s*(\[.*?\]),\s*paths\s*=\s*(\[.*?\]),\s*convexity',source):
        polygons.append((ast.literal_eval(m.group(1)),ast.literal_eval(m.group(2))))
    assert len(polygons)==11
    minx,miny=-15.5,-4.5
    mask=np.zeros((round(9/res)+1,round(31/res)+1),np.uint8)
    for points,paths in polygons:
        pts=np.array(points);temp=np.zeros_like(mask)
        for index,path in enumerate(paths):
            pix=np.rint((pts[np.array(path)]-[minx,miny])/res).astype(np.int32)
            cv2.fillPoly(temp,[pix],255 if index==0 else 0)
        mask=cv2.bitwise_or(mask,temp)
    return mask,(99.5330677+minx,122+miny)

def text_mask(res=.05):
    font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',round(2.2/res))
    label='Leonard van Hemert';bbox=font.getbbox(label)
    im=Image.new('L',(bbox[2]-bbox[0]+4,bbox[3]-bbox[1]+4),0)
    ImageDraw.Draw(im).text((2-bbox[0],2-bbox[1]),label,font=font,fill=255)
    mask=(np.array(ImageOps.mirror(im))>=128).astype(np.uint8)*255
    return mask,(99.5330677-mask.shape[1]*res/2,132-mask.shape[0]*res/2)

def extrude_mask(mask,origin,res=.05,z0=-.02,z1=.4):
    # Closed grid-aligned 3D surface. Separate cells share the vertices of each
    # grid edge; boundary walls are added only where the neighbouring cell is off.
    vertices={};faces=[]
    def V(i,j,k):
        t=(i,j,k)
        if t not in vertices:vertices[t]=len(vertices)
        return vertices[t]
    def quad(a,b,c,d):faces.extend([(V(*a),V(*b),V(*c)),(V(*a),V(*c),V(*d))])
    h,w=mask.shape
    for j,i in np.argwhere(mask>0):
        i=int(i);j=int(j)
        faces.extend([(V(i,j,0),V(i+1,j+1,0),V(i+1,j,0)),(V(i,j,0),V(i,j+1,0),V(i+1,j+1,0)),
                      (V(i,j,1),V(i+1,j,1),V(i+1,j+1,1)),(V(i,j,1),V(i+1,j+1,1),V(i,j+1,1))])
        if i==0 or not mask[j,i-1]:quad((i,j,0),(i,j,1),(i,j+1,1),(i,j+1,0))
        if i==w-1 or not mask[j,i+1]:quad((i+1,j,0),(i+1,j+1,0),(i+1,j+1,1),(i+1,j,1))
        if j==0 or not mask[j-1,i]:quad((i,j,0),(i+1,j,0),(i+1,j,1),(i,j,1))
        if j==h-1 or not mask[j+1,i]:quad((i,j+1,0),(i,j+1,1),(i+1,j+1,1),(i+1,j+1,0))
    coords=np.empty((len(vertices),3),float)
    for (i,j,k),index in vertices.items():coords[index]=(origin[0]+i*res,origin[1]+j*res,z0 if k==0 else z1)
    return coords,np.array(faces,dtype=np.int32)

parts=[]
def add(name,kind,mesh):
    v,f=mesh;check_mesh(v,f,name);ident=len(parts)+1;parts.append((ident,name,kind,v,f));return ident

top=[];bottom=[]
top.append(add('DIY bovenkant STL','normal_part',shell(160.4669,22.5)))
for n,(gx,gy) in enumerate([(-12.315,3.389),(-12.315,30.059),(11.815,3.389),(11.815,30.059)],1):
    x=160.4669323+gx;y=130+gy
    top.append(add(f'OLED-steun {n} 3.2 mm','normal_part',cylinder(x,y,1.,1.6,3.)))
    top.append(add(f'OLED-pen {n} 2.0 mm','normal_part',cylinder(x,y,3.9,1.,1.9)))
top.append(add('USB-C 14 x 10 mm VOORLOPIG','negative_part',box((130.5,102.8,1.5),(136.5,116.8,11.5))))
for side in (-1,1):
    top.append(add(f'Boven coax {side:+d} 7.5 mm','negative_part',cylinder(160.4669323+side*15.3,168.5,18,3.75,5,64,'-y')))
bottom.append(add('DIY onderkant STL','normal_part',shell(99.5331,14.5)))
for n,(gx,gy) in enumerate([(-21,-2.5),(21,-2.5),(-4.5,24),(4.5,24)],1):
    x=99.5330677-gx;y=130+gy
    bottom.append(add(f'Printsteun {n} 4.8 mm','normal_part',cylinder(x,y,1.,2.4,5.2)))
    bottom.append(add(f'Centreerpen {n} 1.8 mm','normal_part',cylinder(x,y,6.1,.9,1.85)))
for side in (-1,1):
    bottom.append(add(f'Onder coax {side:+d} 7.5 mm','negative_part',cylinder(99.5330677-side*15.3,168.5,6.,3.75,5,64,'-y')))
mask,origin=logo_mask();bottom.append(add('Vepando logo gravure 0.4 mm raster','negative_part',extrude_mask(mask,origin)))
mask,origin=text_mask();bottom.append(add('Leonard van Hemert gravure 0.4 mm raster','negative_part',extrude_mask(mask,origin)))

core='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
ET.register_namespace('',core)
q=lambda s:'{%s}%s'%(core,s)
model=ET.Element(q('model'),{'unit':'millimeter','{http://www.w3.org/XML/1998/namespace}lang':'en-US'})
ET.SubElement(model,q('metadata'),{'name':'Application'}).text='BambuStudio-02.09.01.70'
ET.SubElement(model,q('metadata'),{'name':'BambuStudio:3mfVersion'}).text='1'
ET.SubElement(model,q('metadata'),{'name':'Title'}).text='Vepando DIY behuizing concept - niet printen'
resources=ET.SubElement(model,q('resources'))
for ident,name,kind,v,f in parts:
    obj=ET.SubElement(resources,q('object'),{'id':str(ident),'type':'model'})
    mesh=ET.SubElement(obj,q('mesh'));vs=ET.SubElement(mesh,q('vertices'));ts=ET.SubElement(mesh,q('triangles'))
    for x,y,z in v:ET.SubElement(vs,q('vertex'),{'x':f'{x:.6f}','y':f'{y:.6f}','z':f'{z:.6f}'})
    for a,b,c in f:ET.SubElement(ts,q('triangle'),{'v1':str(a),'v2':str(b),'v3':str(c)})
parents=[]
for name,ids in [('BOVEN DIY CONCEPT',top),('ONDER DIY CONCEPT',bottom)]:
    ident=len(parts)+len(parents)+1;parents.append((ident,name,ids))
    obj=ET.SubElement(resources,q('object'),{'id':str(ident),'type':'model'})
    comps=ET.SubElement(obj,q('components'))
    for n in ids:ET.SubElement(comps,q('component'),{'objectid':str(n)})
build=ET.SubElement(model,q('build'))
for ident,name,ids in parents:
    ET.SubElement(build,q('item'),{'objectid':str(ident),'printable':'1' if printable else '0'})
conf=ET.Element('config')
for ident,name,ids in parents:
    obj=ET.SubElement(conf,'object',{'id':str(ident)})
    ET.SubElement(obj,'metadata',{'key':'name','value':name})
    ET.SubElement(obj,'metadata',{'key':'extruder','value':'1'})
    for n in ids:
        _,part_name,kind,v,f=parts[n-1]
        part=ET.SubElement(obj,'part',{'id':str(n),'subtype':kind})
        ET.SubElement(part,'metadata',{'key':'name','value':part_name})

# The Bambu CLI crashes on this machine when the 3MF has no full project
# settings. Copy the reference settings but blank ALL printer/filament custom
# G-code, set black, and explicitly mark all parts non-printable by default.
# These incomplete inherited settings are NOT suitable for running a printer.
with ZipFile(source_3mf) as z:settings=json.loads(z.read('Metadata/project_settings.config'))
for key,value in list(settings.items()):
    if key.endswith('_gcode'):
        settings[key]=['']*len(value) if isinstance(value,list) else ''
if 'filament_colour' in settings:settings['filament_colour']=['#000000']*len(settings['filament_colour'])
content='''<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>'''
rels='''<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'''
with ZipFile(out,'w',ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml',content);z.writestr('_rels/.rels',rels)
    z.writestr('3D/3dmodel.model',ET.tostring(model,encoding='utf-8',xml_declaration=True))
    z.writestr('Metadata/model_settings.config',ET.tostring(conf,encoding='utf-8',xml_declaration=True))
    z.writestr('Metadata/project_settings.config',json.dumps(settings,ensure_ascii=False))
with ZipFile(out) as z:assert z.testzip() is None
print(f'Created {out}; printable={printable}, parts={len(parts)}, normal={sum(p[2]=="normal_part" for p in parts)}, negative={sum(p[2]=="negative_part" for p in parts)}')
print('All part meshes passed edge-incidence/orientation checks; self-intersections and physical assembly are not verified.')
print('Bambu negative volumes are slicer-specific; the CLI STL export is not safe for these cuts.')
