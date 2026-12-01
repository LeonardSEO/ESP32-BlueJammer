#!/usr/bin/env python3
"""Make an inspection image from this Gerber export and the Excellon drills.

This is deliberately limited to the commands present in this design: metric
4.6 absolute coordinates, straight silk draws, simple filled silk regions,
C/R/RoundRect flashes and round decimal drills. It renders copper *pad flashes*
through mask openings, not tracks or zones. No production sign-off is implied.
Requires existing NumPy, OpenCV (cv2), and Pillow installations.
"""
from pathlib import Path
import re
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
base = root / 'controle/gerber-doorsteek/carrier_doorsteek'
scale = 32
margin = 1.5
xmin, ymin, xmax, ymax = 100.85, 100.8, 149.15, 162.0
width = round((xmax - xmin + 2 * margin) * scale) + 1
height = round((ymax - ymin + 2 * margin) * scale) + 1

def pixel(x, y):
    return (round((x - xmin + margin) * scale), round((-y - ymin + margin) * scale))

def check_header(data):
    assert '%FSLAX46Y46*%' in data and '%MOMM*%' in data
    assert data.count('%LPD*%') == 1 and '%LPC*%' not in data
    assert not re.search(r'%(?:LM|LR|LS|SR|IR|OF|MI|AS)[^%]*%', data), 'Gerber transforms are not supported.'
    assert not re.search(r'G0[23]\*', data), 'Arcs are not supported.'

def aperture_table(data):
    table = {}
    for number, shape, params in re.findall(r'^%ADD(\d+)([A-Za-z0-9]+),([^*]+)\*%$', data, re.M):
        assert shape in ('C', 'R', 'RoundRect'), shape
        table[number] = (shape, tuple(float(v) for v in params.split('X')))
    assert table
    return table

def flash_table(data):
    check_header(data)
    apertures = aperture_table(data)
    active = None
    flashes = []
    for line in data.splitlines():
        select = re.fullmatch(r'D(\d+)\*', line)
        if select:
            active = select.group(1)
        flash = re.fullmatch(r'X(-?\d+)Y(-?\d+)D03\*', line)
        if flash:
            assert active in apertures, line
            flashes.append((int(flash.group(1))/1e6, int(flash.group(2))/1e6, apertures[active]))
        elif 'D03*' in line:
            raise AssertionError(f'Unsupported flash command: {line}')
    return flashes

def draw_flash(mask, x, y, aperture):
    shape, params = aperture
    px, py = pixel(x, y)
    if shape == 'C':
        assert len(params) == 1
        cv2.circle(mask, (px, py), round(params[0] * scale / 2), 255, -1)
    elif shape == 'R':
        assert len(params) == 2
        hx, hy = (p * scale / 2 for p in params)
        cv2.rectangle(mask, (round(px-hx),round(py-hy)), (round(px+hx),round(py+hy)), 255, -1)
    else:
        assert len(params) == 10 and params[-1] == 0
        radius = params[0]
        points = [pixel(x + params[i], y + params[i+1]) for i in (1,3,5,7)]
        cv2.fillPoly(mask, [np.asarray(points, dtype=np.int32)], 255)
        thickness = max(1, round(2 * radius * scale))
        for p, q in zip(points, points[1:] + points[:1]):
            cv2.line(mask, p, q, 255, thickness, cv2.LINE_8)
            cv2.circle(mask, p, round(radius * scale), 255, -1)

def flash_mask(flashes):
    mask = np.zeros((height, width), dtype=np.uint8)
    for x, y, aperture in flashes:
        draw_flash(mask, x, y, aperture)
    return mask

def silk_mask(data):
    check_header(data)
    apertures = aperture_table(data)
    mask = np.zeros((height, width), dtype=np.uint8)
    current = None
    active = None
    region = None
    region_count = 0
    for raw in data.splitlines():
        line = raw.strip()
        if not line or line.startswith('G04') or line in ('G01*', 'M02*'):
            continue
        if line.startswith('%'):
            assert line.startswith(('%TF.', '%TA.', '%TO.', '%TD*%', '%FSLAX46Y46*%',
                                    '%MOMM*%', '%LPD*%', '%ADD')), line
            continue
        select = re.fullmatch(r'D(\d+)\*', line)
        if select:
            active = select.group(1)
            assert active in apertures
            continue
        if line == 'G36*':
            assert region is None
            region = []
            continue
        if line == 'G37*':
            assert region is not None and len(region) >= 4 and region[0] == region[-1]
            cv2.fillPoly(mask, [np.asarray(region, dtype=np.int32)], 255)
            region = None
            region_count += 1
            continue
        coord = re.fullmatch(r'X(-?\d+)Y(-?\d+)D0([12])\*', line)
        if not coord:
            raise AssertionError(f'Unsupported silk command: {line}')
        point = pixel(int(coord.group(1))/1e6, int(coord.group(2))/1e6)
        if coord.group(3) == '2':
            if region is not None:
                assert not region, 'Multiple region contours unsupported.'
                region.append(point)
        else:
            assert current is not None
            if region is not None:
                region.append(point)
            else:
                assert active in apertures and apertures[active][0] == 'C'
                diameter = apertures[active][1][0]
                t = max(1, round(diameter * scale))
                cv2.line(mask, current, point, 255, t, cv2.LINE_8)
                cv2.circle(mask, current, round(diameter*scale/2), 255, -1)
                cv2.circle(mask, point, round(diameter*scale/2), 255, -1)
        current = point
    assert region is None
    return mask, region_count

def drill_mask(kind):
    data = Path(str(base) + f'-{kind}.drl').read_text()
    assert 'METRIC' in data and 'G90' in data
    tools = {n:float(d) for n,d in re.findall(r'^T(\d+)C([0-9.]+)$', data, re.M)}
    active = None
    mask = np.zeros((height, width), dtype=np.uint8)
    count = 0
    for line in data.splitlines():
        tool = re.fullmatch(r'T(\d+)', line)
        coord = re.fullmatch(r'X(-?[0-9.]+)Y(-?[0-9.]+)', line)
        if tool:
            active = tool.group(1)
        elif coord:
            assert active in tools
            cv2.circle(mask, pixel(float(coord.group(1)),float(coord.group(2))),
                       round(tools[active]*scale/2), 255, -1)
            count += 1
        elif line.startswith(('X','Y')):
            raise AssertionError(f'Unsupported drill command: {line}')
    return mask, count

# The canvas bounds must agree with the actual four-segment profile.
edge = Path(str(base) + '-Edge_Cuts.gm1').read_text()
check_header(edge)
coords = re.findall(r'^X(-?\d+)Y(-?\d+)D0[12]\*$', edge, re.M)
assert len(coords) == 8
ex = [int(x)/1e6 for x,y in coords]
ey = [-int(y)/1e6 for x,y in coords]
assert (min(ex), min(ey), max(ex), max(ey)) == (xmin, ymin, xmax, ymax)

# Restrict the custom RoundRect renderer to the exact KiCad macro used here.
expected_macro = ['4,1,4,$2,$3,$4,$5,$6,$7,$8,$9,$2,$3,0',
                  '1,1,$1+$1,$2,$3', '1,1,$1+$1,$4,$5',
                  '1,1,$1+$1,$6,$7', '1,1,$1+$1,$8,$9',
                  '20,1,$1+$1,$2,$3,$4,$5,0', '20,1,$1+$1,$4,$5,$6,$7,0',
                  '20,1,$1+$1,$6,$7,$8,$9,0', '20,1,$1+$1,$8,$9,$2,$3,0']
def check_macro(data):
    macros = re.findall(r'%AMRoundRect\*(.*?)%', data, re.S)
    assert len(macros) == 1
    commands = [s.strip() for s in macros[0].split('*') if s.strip() and not s.strip().startswith('0 ')]
    assert commands == expected_macro, commands

def read(name):
    return Path(str(base)+name).read_text()

pth, pth_count = drill_mask('PTH')
npth, npth_count = drill_mask('NPTH')
assert (pth_count, npth_count) == (63, 6)
drills = cv2.bitwise_or(pth, npth)
panels = []
for side, cu_ext, mask_ext, silk_ext, expected_flashes, expected_regions in (
        ('F','gtl','gts','gto',75,0), ('B','gbl','gbs','gbo',67,11)):
    cu = read(f'-{side}_Cu.{cu_ext}')
    mask = read(f'-{side}_Mask.{mask_ext}')
    silk = read(f'-{side}_Silkscreen.{silk_ext}')
    check_macro(cu)
    check_macro(mask)
    cu_flashes = flash_table(cu)
    mask_flashes = flash_table(mask)
    assert len(cu_flashes) == expected_flashes
    pads = cv2.bitwise_and(flash_mask(cu_flashes), flash_mask(mask_flashes))
    silk_pixels, regions = silk_mask(silk)
    assert regions == expected_regions
    visible_drills = cv2.bitwise_and(drills, flash_mask(mask_flashes))
    canvas = np.zeros((height,width,3), dtype=np.uint8)
    canvas[:] = (240,242,239)
    x1,y1=pixel(xmin,-ymin); x2,y2=pixel(xmax,-ymax)
    cv2.rectangle(canvas,(x1,y1),(x2,y2),(17,22,22),-1)
    canvas[pads>0] = (204,199,177)
    canvas[visible_drills>0] = (9,12,12)
    canvas[silk_pixels>0] = (244,245,236)
    cv2.rectangle(canvas,(x1,y1),(x2,y2),(104,111,105),2)
    if side == 'B':
        canvas = cv2.flip(canvas, 1)
    panels.append(Image.fromarray(canvas))
    print(f'{side}: {len(cu_flashes)} copper flashes, {len(mask_flashes)} mask flashes, {regions} silk regions rendered.')

left, right = panels
page = Image.new('RGB',(2*width+180,height+250),(240,242,239))
draw=ImageDraw.Draw(page)
fontpath='/System/Library/Fonts/Supplemental/Arial.ttf'
boldpath='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
try:
    title=ImageFont.truetype(boldpath,50)
    subtitle=ImageFont.truetype(fontpath,28)
    caption=ImageFont.truetype(boldpath,30)
except OSError:
    title=subtitle=caption=ImageFont.load_default()
draw.text((50,25),'GERBERCONTROLE  /  VEPANDO ESP32-CARRIER',font=title,fill=(24,36,32))
draw.text((50,95),'Opdruk, padflashes en zichtbare boringen uit de doorsteekexport',font=subtitle,fill=(71,84,78))
draw.text((50,145),'VOORZIJDE',font=caption,fill=(24,36,32))
draw.text((width+110,145),'ACHTERZIJDE  /  VAN ACHTEREN BEKEKEN',font=caption,fill=(24,36,32))
page.paste(left,(50,190));page.paste(right,(width+110,190))
draw.text((50,height+202),'Weergave ter controle: koperbanen, kopervlakken en tented via’s zijn niet zichtbaar.',font=subtitle,fill=(71,84,78))
out=root/'controle/gerber-opdruk-en-boringen.png'
page.save(out)
print(f'Image: {out}')
print('Inspection image only: raster rounding, all tracks/zones, manufacturing and physical fit are not validated.')
