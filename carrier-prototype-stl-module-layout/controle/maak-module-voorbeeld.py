#!/usr/bin/env python3
"""Draw an illustrative XY projection of the documented module example.

The dimensions and positions agree with controle-module-voorbeeld.py, but
the image is not a 3D model or an assembled-case fit test. Requires Pillow.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
regular = '/System/Library/Fonts/Supplemental/Arial.ttf'
bold = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
font = lambda n: ImageFont.truetype(regular, n)
heavy = lambda n: ImageFont.truetype(bold, n)
image = Image.new('RGB', (1600, 1300), '#f5f6f3')
d = ImageDraw.Draw(image)
d.text((55, 35), 'MODULES / grotere maat als voorbeeld', font=heavy(37), fill='#1b2520')
d.text((55, 88), 'Bovenaanzicht in het vlak  •  de onderdelen liggen op verschillende dieptes', font=font(22), fill='#526158')

scale, x0, y0 = 14, 470, 160
def p(x, y): return x0 + x * scale, y0 + (y + 37.3) * scale
def rect(bounds, **kwargs):
    x1, y1, x2, y2 = bounds
    d.rectangle((*p(x1, y1), *p(x2, y2)), **kwargs)

# Board outline, displayed without assuming that a PCB outline is the case wall.
rect((-24.15, -34.2, 24.15, 27), fill='#e7eae6', outline='#74857a', width=3)
d.text(p(-18, -27), 'CARRIER', font=heavy(25), fill='#738179')
for cx in (-15.3, 15.3):
    # 18 x 33.4 mm example and existing 15 x 30 mm guide.
    rect((cx-9, 2.8, cx+9, 36.2), fill='#d7e5e8', outline='#2f7581', width=4)
    rect((cx-7.5, 4.5, cx+7.5, 34.5), outline='#839faf', width=2)
    x, y = p(cx, 12)
    d.text((x, y), '18 × 33,4', font=heavy(19), fill='#2e6f79', anchor='mm')
    x, y = p(cx, 15)
    d.text((x, y), 'voorbeeld', font=font(18), fill='#2e6f79', anchor='mm')

for sx, sy in [(-21, -2.5), (21, -2.5), (-4.5, 24), (4.5, 24)]:
    x, y = p(sx, sy)
    radius = 2.4 * scale
    d.ellipse((x-radius, y-radius, x+radius, y+radius), fill='#df9a55', outline='#92521f', width=3)
    r = .9 * scale
    d.ellipse((x-r, y-r, x+r, y+r), fill='#fff4e5', outline='#92521f', width=2)
# Highlight the 0.6 mm planar penetration into each middle support.
for cx in (-15.3, 15.3):
    sx = -4.5 if cx < 0 else 4.5
    edge = cx + 9 if cx < 0 else cx - 9
    inner = sx - 2.4 if cx < 0 else sx + 2.4
    rect((min(edge, inner), 23.45, max(edge, inner), 24.55), fill='#c74830')

x = 960
d.text((x, 205), 'Bestaand proefkader', font=heavy(25), fill='#1b2520')
d.text((x, 245), '15 × 30 × 3 mm', font=font(24), fill='#688492')
d.text((x, 310), 'Fabrikantvoorbeeld', font=heavy(25), fill='#1b2520')
d.text((x, 350), '18 × 33,4 × 3,68 mm', font=font(24), fill='#2f7581')
d.text((x, 388), 'zonder SMA en pennen', font=font(21), fill='#526158')
d.text((x, 455), 'Oranje: conceptsteunen', font=heavy(25), fill='#92521f')
d.text((x, 495), 'Rood: overlap in het vlak', font=font(23), fill='#b13b2c')
d.text((x, 533), 'ca. 0,6 mm bij de middelste', font=font(21), fill='#526158')
d.text((x, 567), 'steunen op deze proefplaats', font=font(21), fill='#526158')
d.text((x, 645), 'De grotere module is een', font=font(22), fill='#526158')
d.text((x, 680), 'voorbeeld, geen gekozen', font=font(22), fill='#526158')
d.text((x, 715), 'onderdeel of definitieve', font=font(22), fill='#526158')
d.text((x, 750), 'montagepositie.', font=font(22), fill='#526158')
d.text((55, 1235), 'De proef gebruikt de reguliere DIY-STL. SMA, pennen en echte montage zijn niet getoond.', font=font(20), fill='#526158')
image.save(root / 'module-groter-voorbeeld.png')
