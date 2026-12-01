#!/usr/bin/env python3
"""Sample the long switch stem in the formerly unchecked front-panel region.

This complements controle-schakelaar.py, which checks the shorter stem at
depths >= 2.7 mm using a larger 0.5 mm XY guard.  It is not a physical fit,
assembly, finger-access, or actuation test.  Requires NumPy and SciPy.
"""
from pathlib import Path
import math
import re

import numpy as np
from scipy.ndimage import distance_transform_edt

root = Path(__file__).resolve().parents[1]
board = (root / 'carrier_doorsteek.kicad_pcb').read_text()
blocks = re.findall(r'(?ms)^\t\(footprint "CarrierLocal:SW2_SKHHDHA010"\n(.*?)^\t\)', board)
if len(blocks) != 1 or '(property "Reference" "SW2"' not in blocks[0]:
    raise SystemExit('SW2 footprint changed; review this study.')
position = re.search(r'\(at\s+([-\d.]+)\s+([-\d.]+)(?:\s+([-\d.]+))?\)', blocks[0])
if not position or tuple(float(n or 0) for n in position.groups()) != (129.65, 130.9, 0.):
    raise SystemExit('SW2 position or orientation changed; review this study.')
if 'steun_boven_z = 6.2;' not in (root / 'behuizing-vepando-concept.scad').read_text():
    raise SystemExit('PCB depth assumption changed; review this study.')

# Load the same reference-hash-checked original STL and sectioning function as
# the other analyses, without rerunning the unrelated bare-board calculation.
source = root / 'controle/controle-passing.py'
prefix = source.read_text().split('# Read the actual rectangle and guard', 1)[0]
env = {'__file__': str(source), '__name__': '_case_geometry'}
exec(compile(prefix, str(source), 'exec'), env)
X, Y, section, top = (env[k] for k in ('X', 'Y', 'section', 'top'))
cx, cy = 129.65 + 3.25 - 125, 130.9 + 2.25 - 135

# Both a nominal 3.0 mm stem and a 0.2 mm radial guard.  The latter is a
# sensitivity sample, not a complete tolerance stack-up.
for radius in (1.5, 1.7):
    area = (X[None, :] - cx)**2 + (Y[:, None] - cy)**2 <= radius**2
    minimum, witness = float('inf'), None
    for depth in np.arange(.1, 2.71, .2):
        solid = section(top, depth)
        collisions = int((area & solid).sum())
        clearance = float((distance_transform_edt(~solid) * .1)[area].min())
        if clearance < minimum:
            minimum, witness = clearance, depth
        if collisions:
            raise SystemExit(f'r={radius:.1f} mm intersects at front depth {depth:.1f} mm ({collisions} grid points)')
    print(f'r={radius:.1f} mm: no sampled intersection; minimum additional XY grid distance {minimum:.2f} mm at depth {witness:.1f} mm')
# The simplified OLED outline is the same one used by controle-oled-326.py.
# This is a planar check only: cables, screen components and mounting omitted.
oled = [(-14.855, 14.355, 5.929, 32.599),
        (-14.855, -9.775, .849, 5.929),
        (9.275, 14.355, .849, 5.929)]
centre_to_oled = min(math.hypot(max(x0-cx, 0., cx-x1), max(y0-cy, 0., cy-y1))
                     for x0, x1, y0, y1 in oled)
gap = centre_to_oled - 1.7
if gap <= 0:
    raise SystemExit(f'Guarded stem overlaps simplified OLED plan: {gap:.2f} mm')
print(f'Guarded stem vs simplified OLED board outline: nominal planar gap {gap:.2f} mm')
print('Nominal stem projection: 17.0 - 16.2 = 0.8 mm beyond the assumed front face.')
print('Verify real case closure, part and board tolerances, actuation travel and assembly.')
