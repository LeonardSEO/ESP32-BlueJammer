from pathlib import Path
import runpy,numpy as np
from PIL import Image,ImageDraw,ImageFont
r=Path(__file__).resolve().parents[1]
e=runpy.run_path(str(r/'controle/controle-passing.py'));section=e['section'];top=e['top'];bottom=e['bottom']
C=Image.new('RGB',(1530,1270),'#f4f6f3');d=ImageDraw.Draw(C)
b='/System/Library/Fonts/Supplemental/Arial Bold.ttf';f='/System/Library/Fonts/Supplemental/Arial.ttf'
font=lambda s:ImageFont.truetype(f,s);bold=lambda s:ImageFont.truetype(b,s)
d.text((65,35),'SLUITING / doorsneden originele DIY-behuizing',font=bold(34),fill='#1d2822')
d.text((65,90),'De schalen zijn digitaal gecentreerd; de werkelijke sluiting is niet bekend.',font=font(22),fill='#506158')
for n,(floor,z) in enumerate(((23.75,22.475),(24.25,20.225))):
 a=section(top,z);q=section(bottom,floor-z);over=a&q
 image=np.empty((*a.shape,3),dtype=np.uint8);image[:]=[247,248,245];image[a]=[74,104,111];image[q]=[139,156,145];image[over]=[199,72,48]
 im=Image.fromarray(image).resize((570,747),Image.Resampling.NEAREST);x=80+n*760
 C.paste(im,(x,225));d=ImageDraw.Draw(C)
 d.text((x,155),f'Buitendiepte {floor:.2f} mm',font=bold(25),fill='#1d2822')
 d.text((x,190),f'Doorsnede op {z:.3f} mm frontdiepte',font=font(20),fill='#506158')
 d.rectangle((x,225,x+570,972),outline='#a0ada4',width=2)
 d.text((x,990),f'{int(over.sum())} overlappende rasterpunten',font=font(21),fill='#9d3e2e')
for i,(c,t) in enumerate((('#4a686f','Voorste schaal'),('#8b9c91','Achterste schaal'),('#c74830','Overlap'))):
 x=85+i*300;d.rectangle((x,1085,x+22,1107),fill=c);d.text((x+32,1081),t,font=font(20),fill='#35463d')
d.text((65,1165),'Twee voorbeeldhoogtes; rode vlakken duiden doorsnijding aan in deze aangenomen positie.',font=font(20),fill='#506158')
d.text((65,1198),'Dit is geen gerenderde aangepaste behuizing of fysieke pasproef.',font=font(20),fill='#506158')
C.save(r/'sluiting-passtudie.png')
