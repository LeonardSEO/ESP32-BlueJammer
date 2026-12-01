#!/usr/bin/env python3
"""Study tentative Adafruit 326 locating posts in the original DIY shell.

This checks simplified geometry only; no OLED, pin/socket, plug or printed
assembly is physically verified. Requires NumPy and SciPy.
"""
from pathlib import Path
import math
import re
import numpy as np

root = Path(__file__).resolve().parents[1]
board = (root / 'carrier_doorsteek.kicad_pcb').read_text()
blocks = re.findall(r'(?ms)^\t\(footprint "Connector_PinHeader_2.54mm:PinHeader_1x0[234]_P2.54mm_Vertical"\n(.*?)^\t\)', board)
positions = {}
for block in blocks:
    ref = re.search(r'\(property "Reference" "(J[345])"', block)
    at = re.search(r'\(at\s+([-\d.]+)\s+([-\d.]+)(?:\s+([-\d.]+))?\)', block)
    if ref and at:
        positions[ref.group(1)] = tuple(float(n or 0) for n in at.groups())
if positions != {'J3': (121.5, 131.5, 0.), 'J4': (115., 131.4, 0.), 'J5': (141.5, 131.1, 0.)}:
    raise SystemExit(f'Carrier headers changed: {positions}; reassess this study')

source = root / 'controle/controle-passing.py'
env = {'__file__': str(source), '__name__': '_case_geometry'}
exec(compile(source.read_text().split('# Read the actual rectangle and guard', 1)[0], str(source), 'exec'), env)
X, Y, section, top = (env[k] for k in ('X', 'Y', 'section', 'top'))

# Manufacturer's cited Adafruit 326 STEMMA QT board drawing: four 2.5 mm
# holes at (2.54, 2.54), (26.67, 2.54), (2.54, 29.21), (26.67, 29.21).
# This is the same nominal placement as controle-oled-326.py, not a measured
# module. Offsets centre its nominal active pixels in the source STL window.
offset = (-14.855, .849)
holes = [(x + offset[0], y + offset[1]) for x in (2.54, 26.67) for y in (2.54, 29.21)]
body_r, pin_r, hole_r = 1.6, 1.0, 1.25
post_start, post_end, pin_end = 1.0, 4.0, 5.8
scad = (root / 'behuizing-vepando-concept.scad').read_text()
for expected in ('oled_steun_diameter = 3.2;', 'oled_pen_diameter = 2.0;',
                 'oled_print_voorkant = 4.0;', 'oled_pen_hoogte = 1.8;',
                 'oled_gaten = [[-12.315, 3.389], [-12.315, 30.059], [11.815, 3.389], [11.815, 30.059]];',
                 'translate([top_midden_x + gat[0], 130.0 + gat[1], 1.0])',
                 'cylinder(h = oled_print_voorkant - 1.0, d = oled_steun_diameter, $fn = 48);',
                 'translate([top_midden_x + gat[0], 130.0 + gat[1], oled_print_voorkant - 0.1])',
                 'cylinder(h = oled_pen_hoogte + 0.1, d = oled_pen_diameter, $fn = 48);'):
    if expected not in scad:
        raise SystemExit(f'OLED support source changed: {expected}')
print(f'Assumed four locating posts: Ø{2*body_r:.1f} mm, pins Ø{2*pin_r:.1f} mm; OLED PCB front depth {post_end:.1f} mm')
print(f'Nominal pin-to-hole radial clearance: {hole_r-pin_r:.2f} mm; pin projection past assumed 1.6 mm OLED PCB: {pin_end-post_end-1.6:.2f} mm')
if not (0 < pin_r < hole_r < body_r and post_start < 1.5 < post_end < pin_end):
    raise SystemExit('Invalid proposed support dimensions')

masks = [((X[None, :] - cx)**2 + (Y[:, None] - cy)**2 <= body_r**2) for cx, cy in holes]
anchor = section(top, 1.4)
for index, mask in enumerate(masks, 1):
    if (mask & ~anchor).any():
        raise SystemExit(f'Support {index}: sampled anchor disk does not sit within the original front panel')
for depth in np.arange(1.6, pin_end + .001, .1):
    shell = section(top, float(depth))
    for index, mask in enumerate(masks, 1):
        if (mask & shell).any():
            raise SystemExit(f'Support {index}: front-shell collision at Z={depth:.2f} mm')

# Approximate panel glass rectangle from the cited Adafruit board drawing and
# projected header body rectangles from controle-oled-326.py. These omit real
# components, cable bends, fasteners, tolerances and the actual assembled Z.
glass = (-13.6, 13.1, 8.522, 27.782)
headers = {'J3': (-4.77, -2.23, -4.77, 5.39),
           'J4': (-11.27, -8.73, -4.87, .21),
           'J5': (15.23, 17.77, -5.17, 2.45)}
def point_rect_distance(cx, cy, rect):
    x0, x1, y0, y1 = rect
    return math.hypot(max(x0-cx, 0., cx-x1), max(y0-cy, 0., cy-y1))
for index, (cx, cy) in enumerate(holes, 1):
    glass_gap = point_rect_distance(cx, cy, glass) - body_r
    header_gap = min(point_rect_distance(cx, cy, r) for r in headers.values()) - body_r
    print(f'{index}: centre ({cx:.3f}, {cy:.3f}) mm; glass gap {glass_gap:.3f} mm; closest header gap {header_gap:.3f} mm')
    if min(glass_gap, header_gap) < .5:
        raise SystemExit(f'Support {index}: less than 0.5 mm nominal planar gap')
print('All supports sampled as anchored and clear of original front shell over Z=1.6–5.8 mm.')
print('No screen assembly, actual mounting face, clips, cable, screw, PCB tolerance or printed case was checked.')
