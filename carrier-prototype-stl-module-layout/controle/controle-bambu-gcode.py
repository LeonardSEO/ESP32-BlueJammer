#!/usr/bin/env python3
"""Compare sampled extrusion centrelines in three TEMPORARY Bambu slices.

This is not a printer program, mesh boolean, physical fit check, or proof of
all clearances. Use only locally generated test 3MFs with no printer G-code.
"""
from pathlib import Path
from zipfile import ZipFile
from PIL import Image,ImageDraw,ImageFont,ImageOps
import argparse, ast, math, re
import cv2
import numpy as np

root=Path(__file__).resolve().parents[1]

def layers(path):
    with ZipFile(path) as z:
        names=[n for n in z.namelist() if n.endswith('.gcode')]
        assert len(names)==1,(path,names)
        text=z.read(names[0]).decode()
    assert 'M83' in text and 'G90' in text,'Expected relative extrusion and absolute XY.'
    out={}
    for item in text.split('; CHANGE_LAYER')[1:]:
        h=re.search(r'; Z_HEIGHT:\s*([0-9.]+)',item)
        if h:out[round(float(h[1]),2)]=item
    return out

def paths(layer,objectname):
    x=y=None;inside=False
    for line in layer.splitlines():
        if line.startswith('EXCLUDE_OBJECT_START '):inside=objectname in line
        if line.startswith('EXCLUDE_OBJECT_END'):inside=False
        if not re.match(r'^G[0123](?:\s|$)',line):continue
        attrs=dict(re.findall(r'([XYEIJ])(-?(?:\d+(?:\.\d*)?|\.\d+))',line))
        nx=float(attrs['X']) if 'X'in attrs else x;ny=float(attrs['Y']) if 'Y'in attrs else y;e=float(attrs.get('E','0'))
        if x is not None and y is not None and nx is not None and ny is not None and e>0 and inside:
            if line.startswith('G1 '):
                n=max(1,int(math.hypot(nx-x,ny-y)/.05))
                pts=((x+(nx-x)*t/n,y+(ny-y)*t/n) for t in range(n+1))
            elif line.startswith(('G2 ','G3 ')):
                assert 'I'in attrs or 'J'in attrs, f'Unsupported arc: {line}'
                cx=x+float(attrs.get('I','0'));cy=y+float(attrs.get('J','0'))
                radius=math.hypot(x-cx,y-cy);a=math.atan2(y-cy,x-cx);b=math.atan2(ny-cy,nx-cx)
                if line.startswith('G2 '):
                    while b>=a:b-=2*math.pi
                else:
                    while b<=a:b+=2*math.pi
                n=max(1,int(radius*abs(b-a)/.05))
                pts=((cx+radius*math.cos(a+(b-a)*t/n),cy+radius*math.sin(a+(b-a)*t/n)) for t in range(n+1))
            else:pts=()
            yield pts
        x,y=nx,ny

def rect_hits(layer,obj,box):
    count=0
    for pts in paths(layer,obj):
        if any(box[0]<=x<=box[1] and box[2]<=y<=box[3] for x,y in pts):count+=1
    return count

def logo_mask(res=.05):
    source=(root/'branding/vepando-logo.scad').read_text();polys=[]
    for m in re.finditer(r'polygon\(points\s*=\s*(\[.*?\]),\s*paths\s*=\s*(\[.*?\]),\s*convexity',source):
        polys.append((ast.literal_eval(m[1]),ast.literal_eval(m[2])))
    assert len(polys)==11
    minx,miny=-15.5,-4.5;mask=np.zeros((round(9/res)+1,round(31/res)+1),np.uint8)
    for points,rings in polys:
        p=np.array(points);temp=np.zeros_like(mask)
        for i,ring in enumerate(rings):
            xy=np.rint((p[np.array(ring)]-[minx,miny])/res).astype(np.int32)
            cv2.fillPoly(temp,[xy],255 if i==0 else 0)
        mask=cv2.bitwise_or(mask,temp)
    return mask,(99.5330677+minx,122+miny)

def name_mask(res=.05):
    font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',round(2.2/res))
    text='Leonard van Hemert';bbox=font.getbbox(text)
    im=Image.new('L',(bbox[2]-bbox[0]+4,bbox[3]-bbox[1]+4),0)
    ImageDraw.Draw(im).text((2-bbox[0],2-bbox[1]),text,font=font,fill=255)
    mask=(np.array(ImageOps.mirror(im))>=128).astype(np.uint8)*255
    return mask,(99.5330677-mask.shape[1]*res/2,132-mask.shape[0]*res/2)

def mask_hits(layer,obj,mask,origin,res=.05):
    mask=cv2.erode(mask,np.ones((3,3),np.uint8),iterations=2)
    h,w=mask.shape;count=0
    for pts in paths(layer,obj):
        for x,y in pts:
            i=math.floor((x-origin[0])/res);j=math.floor((y-origin[1])/res)
            if 0<=i<w and 0<=j<h and mask[j,i]:count+=1;break
    return count

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('with_cuts',type=Path);ap.add_argument('without_cuts',type=Path);ap.add_argument('without_supports',type=Path)
    args=ap.parse_args()
    cut=layers(args.with_cuts);no_cut=layers(args.without_cuts);no_support=layers(args.without_supports)
    checks=[('USB at z=4','BOVEN',4.,(132.4,135.7,104.,115.)),('USB at z=8','BOVEN',8.,(132.4,135.7,104.,115.))]
    for label,xc in [('top left',145.1669323),('top right',175.7669323)]:
        checks.append((label+' coax at z=18','BOVEN',18.,(xc-3.55,xc-3.05,163.6,167.15)))
    for label,xc in [('bottom left',84.2330677),('bottom right',114.8330677)]:
        checks.append((label+' coax at z=2.4','ONDER',2.4,(xc-.8,xc+.8,163.6,167.2)))
    for label,obj,z,box in checks:
        a=rect_hits(cut[z],obj,box);b=rect_hits(no_cut[z],obj,box)
        assert a==0 and b>0,(label,a,b)
        print(f'{label}: with cuts {a}, without cuts {b} extrusion paths in sample.')
    for i,(x,y) in enumerate([(120.5330677,127.5),(78.5330677,127.5),(104.0330677,154),(95.0330677,154)],1):
        for z,r in [(4.,1.8),(6.6,.7),(7.8,.7)]:
            box=(x-r,x+r,y-r,y+r)
            a=rect_hits(cut[z],'ONDER',box);b=rect_hits(no_support[z],'ONDER',box)
            assert a>0 and b==0,(i,z,a,b)
            print(f'Support {i} z={z:g}: present {a}, without support {b} paths in sample.')
    for title,make in [('Logo',logo_mask),('Name',name_mask)]:
        mask,origin=make();a=mask_hits(cut[.2],'ONDER',mask,origin);b=mask_hits(no_cut[.2],'ONDER',mask,origin)
        assert a==0 and b>0,(title,a,b)
        print(f'{title} at z=0.2: with engraving {a}, without engraving {b} paths in eroded mask.')
    print('Centreline sampling only. Extrusion width, actual cut mesh, strength, printer settings and physical fit are unverified.')

if __name__ == '__main__':
    main()
