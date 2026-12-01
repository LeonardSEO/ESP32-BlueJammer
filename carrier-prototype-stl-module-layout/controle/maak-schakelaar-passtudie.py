#!/usr/bin/env python3
"""Draw a qualitative projection from the measured STL and provisional SW2."""
from pathlib import Path
import runpy
import numpy as np
from PIL import Image, ImageDraw, ImageFont
root = Path(__file__).resolve().parents[1]
e = runpy.run_path(str(root/'controle/controle-passing.py'))
X,Y,top,section = (e[k] for k in ('X','Y','top','section'))
solid = section(top, .5)
base = np.empty((*solid.shape,3), dtype=np.uint8)
base[solid] = (61,67,65)
base[~solid] = (231,234,230)
front=Image.fromarray(base).resize((570,746),Image.Resampling.NEAREST)
canvas=Image.new('RGB',(1400,1120),(244,245,242));d=ImageDraw.Draw(canvas)
regular='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def font(path,n):
 try:return ImageFont.truetype(path,n)
 except OSError:return ImageFont.load_default()
d.text((70,55),'SW2  /  frontpaneel',font=font(bold,48),fill=(34,39,37))
d.text((72,125),'Projectie op het frontvlak  ·  verschillende dieptes',font=font(regular,25),fill=(83,91,87))
x0,y0=100,230;canvas.paste(front,(x0,y0));d=ImageDraw.Draw(canvas)
def P(x,y):return (x0+(x+28.5)*10,y0+(y+37.3)*10)
# Board perimeter, switch body and center; the STL shape is the background.
d.rectangle((*P(-24.15,-34.2),*P(24.15,27)),outline=(76,155,204),width=3)
d.rectangle((*P(4.9,-4.85),*P(10.9,1.15)),outline=(246,186,69),width=3)
sx,sy=P(7.9,-1.85);d.ellipse((sx-5,sy-5,sx+5,sy+5),fill=(246,186,69))
d.text((745,215),'Detail van de opening',font=font(bold,28),fill=(34,39,37))
# Enlarged view: aperture measured from the front slice; nominal stem at its PCB location.
px,py=985,495;scale=50
r=3.1*scale;d.ellipse((px-r,py-r,px+r,py+r),outline=(67,76,71),width=5)
offsetx=(7.9-7.85)*scale;offsety=(-1.85+2.95)*scale
sx,sy=px+offsetx,py+offsety; rstem=1.5*scale
d.ellipse((sx-rstem,sy-rstem,sx+rstem,sy+rstem),outline=(207,122,23),width=5)
d.ellipse((px-4,py-4,px+4,py+4),fill=(67,76,71));d.ellipse((sx-4,sy-4,sx+4,sy+4),fill=(207,122,23))
d.line((px,py,sx,sy),fill=(207,122,23),width=3)
d.text((760,715),'Opening: circa 6,2 mm',font=font(regular,25),fill=(50,57,53))
d.text((760,755),'Actuator: nominaal Ø 3,0 mm',font=font(regular,25),fill=(50,57,53))
d.text((760,795),'Hartafstand: circa 1,1 mm',font=font(bold,25),fill=(50,57,53))
d.text((760,850),'Actuator ligt circa 3,2 mm onder',font=font(regular,23),fill=(92,99,94))
d.text((760,882),'de buitenkant; knopkap nog te ontwerpen.',font=font(regular,23),fill=(92,99,94))
d.text((100,1000),'Blauw: PCB-omtrek   ·   Geel: voorlopige switchbody en -hart',font=font(regular,22),fill=(70,78,73))
d.text((100,1038),'De functie van de opening en de fysieke passing zijn niet bevestigd.',font=font(regular,22),fill=(99,106,101))
canvas.save(root/'schakelaar-passtudie.png')
print('Created a front-panel and SW2 projection, not a physical fit proof.')
