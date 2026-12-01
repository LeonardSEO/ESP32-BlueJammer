#!/usr/bin/env python3
"""Draw a plan projection of the provisional Adafruit 326 fit study.

This is not a 3D assembly or a manufacturing drawing. Requires Pillow.
See controle-oled-326.py and oled-keuze-en-passing.md for the assumptions.
"""
from pathlib import Path
import re
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
board = (root / 'carrier_prototype.kicad_pcb').read_text()
blocks = re.findall(r'(?ms)^\t\(footprint "Connector_PinHeader_2.54mm:PinHeader_1x0[234]_P2.54mm_Vertical"\n(.*?)^\t\)', board)
positions = {}
for block in blocks:
    ref = re.search(r'\(property "Reference" "(J[345])"', block)
    at = re.search(r'\(at\s+([-\d.]+)\s+([-\d.]+)(?:\s+([-\d.]+))?\)', block)
    if ref and at:
        positions[ref.group(1)] = (float(at[1]), float(at[2]), float(at[3] or 0))
if positions != {'J3': (121.5, 131.5, 0.), 'J4': (115., 131.4, 0.), 'J5': (141.5, 131.1, 0.)}:
    raise SystemExit('Header placement changed; update the OLED study first.')

font_dir = Path('/System/Library/Fonts/Supplemental')
font = ImageFont.truetype(str(font_dir / 'Arial.ttf'), 22)
small = ImageFont.truetype(str(font_dir / 'Arial.ttf'), 18)
bold = ImageFont.truetype(str(font_dir / 'Arial Bold.ttf'), 24)
title = ImageFont.truetype(str(font_dir / 'Arial Bold.ttf'), 36)
im = Image.new('RGB', (1550, 1300), '#f5f6f3')
d = ImageDraw.Draw(im)
d.text((55, 35), 'OLED / voorlopige passtudie', font=title, fill='#192220')
d.text((55, 85), 'Adafruit 326 • projectie in het vlak • maten in mm', font=font, fill='#52615c')

origin_x, origin_y, scale = 95, 1160, 23
def point(x, y):
    return (origin_x + (x + 18) * scale, origin_y - (y + 8) * scale)
def rect(x1, y1, x2, y2, **kw):
    a, b = point(x1, y2), point(x2, y1)
    d.rectangle((a[0], a[1], b[0], b[1]), **kw)

# The three blue rectangles conservatively cover the PCB and its mounting ears.
rect(-14.855, 5.929, 14.355, 32.599, fill='#d9e7ea', outline='#2a6975', width=3)
rect(-14.855, .849, -9.775, 5.929, fill='#d9e7ea', outline='#2a6975', width=3)
rect(9.275, .849, 14.355, 5.929, fill='#d9e7ea', outline='#2a6975', width=3)
# The sampled original shell window and active OLED pixels lie at different depths.
rect(-11.95, 14.25, 11.45, 26.25, fill='#bfe3cf', outline='#32805b', width=3)
rect(-11.122, 14.818, 10.622, 25.682, fill='#163c33', outline='#163c33', width=2)
d.text(point(-8.8, 21.3), 'ACTIEF BEELD', font=bold, fill='#e7f5eb')
for x in (-12.315, 11.815):
    for y in (3.389, 30.059):
        px, py = point(x, y)
        r = 1.25 * scale
        d.ellipse((px-r, py-r, px+r, py+r), fill='#f5f6f3', outline='#2a6975', width=3)
headers = {'J3': (-4.77, -2.23, -4.77, 5.39), 'J4': (-11.27, -8.73, -4.87, .21), 'J5': (15.23, 17.77, -5.17, 2.45)}
for name, (x1, x2, y1, y2) in headers.items():
    rect(x1, y1, x2, y2, fill='#e0b56d', outline='#875b20', width=3)
    x, y = point(x1, y1)
    d.text((x-2, y+10), name, font=bold, fill='#5c411e')

left = 1010
d.text((left, 175), 'Gebruikte contour', font=bold, fill='#192220')
d.text((left, 215), 'PCB met montageoren', font=font, fill='#2a6975')
d.text((left, 250), '29,21 × 31,75 mm', font=font, fill='#2a6975')
d.text((left, 305), 'Venster in originele STL', font=bold, fill='#192220')
d.text((left, 345), 'ca. 23,4 × 12,0 mm', font=font, fill='#32805b')
d.text((left, 400), 'Actief beeld', font=bold, fill='#192220')
d.text((left, 440), '21,744 × 10,864 mm', font=font, fill='#163c33')
d.text((left, 475), 'gecentreerd aangenomen', font=font, fill='#52615c')
d.text((left, 530), 'Nominale ruimte naast', font=bold, fill='#192220')
d.text((left, 565), 'header-enveloppen:', font=bold, fill='#192220')
d.text((left, 605), 'J3  0,539 mm', font=font, fill='#875b20')
d.text((left, 640), 'J4  0,639 mm', font=font, fill='#875b20')
d.text((left, 675), 'J5  0,875 mm', font=font, fill='#875b20')
d.text((left, 755), 'Onderdelen liggen op', font=font, fill='#52615c')
d.text((left, 788), 'verschillende dieptes.', font=font, fill='#52615c')
d.text((left, 840), 'Stekkers, kabel en houder', font=font, fill='#52615c')
d.text((left, 873), 'zijn niet gemodelleerd.', font=font, fill='#52615c')
d.text((55, 1235), 'Concept • geen fysieke of volledige 3D-passing • zie controle/oled-keuze-en-passing.md', font=small, fill='#52615c')
out = root / 'oled-passtudie.png'
im.save(out)
print('Created', out)
