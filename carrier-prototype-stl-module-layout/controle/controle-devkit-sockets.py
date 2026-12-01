#!/usr/bin/env python3
"""Sample illustrative Samtec 19-pin socket bodies and KiCad courtyards.

Uses the original DIY STL and the same assumed shell alignment as
controle-passing.py. No actual DevKit, plug, pins, tolerances or printed case
is modeled. Requires NumPy and SciPy.
"""
from pathlib import Path
import re
import runpy
import numpy as np
from scipy.ndimage import distance_transform_edt

root = Path(__file__).resolve().parents[1]
board_text = (root / 'carrier_prototype.kicad_pcb').read_text()
footprint_blocks = re.findall(
    r'(?ms)^\t\(footprint "CarrierLocal:DevKit_PinSocket_1x19"\n(.*?)^\t\)',
    board_text,
)
positions = {}
for block in footprint_blocks:
    ref = re.search(r'\(property "Reference" "(J[12])"', block)
    at = re.search(r'\(at\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\)', block)
    if ref and at:
        positions[ref.group(1)] = tuple(float(v) for v in at.groups())
        points = []
        for line in re.findall(r'(?ms)^\t\t\(fp_line\n(.*?)^\t\t\)', block):
            if '(layer "F.CrtYd")' not in line:
                continue
            for kind in ('start', 'end'):
                point = re.search(r'\(' + kind + r'\s+([-\d.]+)\s+([-\d.]+)\)', line)
                if point:
                    points.append(tuple(float(v) for v in point.groups()))
        if not points or (min(p[0] for p in points), max(p[0] for p in points),
                          min(p[1] for p in points), max(p[1] for p in points)) != (-1.77, 1.77, -1.77, 47.49):
            raise SystemExit(f'Courtyard for {ref.group(1)} changed; reassess the envelope.')
if positions != {'J1': (147.86, 102.1, -90.), 'J2': (147.86, 127.5, -90.)}:
    raise SystemExit(f'Socket footprint positions changed: {positions}. Reassess the envelope.')

e = runpy.run_path(str(root / 'controle/controle-passing.py'))
X, Y, section, top, bottom = (e[k] for k in ('X', 'Y', 'section', 'top', 'bottom'))
# Samtec SSW-119-01-G-S catalog: 19 positions x 2.54 + 0.51 = 48.77 mm,
# width 2.41 mm, height 8.51 mm. The assumed PCB top is at depth 16.2 mm.
# The KiCad F.CrtYd is a wider assembly reservation, not the physical body.
envelopes = []
for ref, (cx, cy) in {'J1': (125., 102.1), 'J2': (125., 127.5)}.items():
    for kind, length, width in [('Samtec nominal body', 48.77, 2.41), ('KiCad courtyard', 49.26, 3.54)]:
        x1, x2 = cx - 125 - length / 2, cx - 125 + length / 2
        y1, y2 = cy - 135 - width / 2, cy - 135 + width / 2
        selection = (X[None, :] >= x1) & (X[None, :] <= x2) & (Y[:, None] >= y1) & (Y[:, None] <= y2)
        envelopes.append((f'{ref} {kind}', selection))
worst = {name: (float('inf'), None, None) for name, _ in envelopes}
for depth in sorted(set(np.round(np.append(np.arange(7.69, 16.201, .2), 16.2), 3))):
    solid = section(top, depth)
    for floor in (23.75, 24., 24.25):
        back_depth = floor - depth
        if 0 < back_depth < 14.5:
            solid |= section(bottom, back_depth)
    distance = distance_transform_edt(~solid) * .1
    for name, selection in envelopes:
        minimum = float(distance[selection].min())
        if minimum < worst[name][0]:
            worst[name] = (minimum, float(depth), int((selection & solid).sum()))
for name, (minimum, depth, intersections) in worst.items():
    print(f'{name}: minimum sampled XY clearance {minimum:.2f} mm at depth {depth:.2f} mm; {intersections} intersecting samples')
    if intersections:
        raise SystemExit('An illustrative socket envelope intersects the sampled shell.')
# A nominal 2.64 mm solder tail on a 1.6 mm board extends 1.04 mm behind it.
# Circular 1 mm-radius guards around the 19 pin centres conservatively cover
# the nominal 0.79 x 0.41 mm tails, but do not model actual solder fillets.
for ref, (_, cy) in {'J1': (125., 102.1), 'J2': (125., 127.5)}.items():
    guard = np.zeros((len(Y), len(X)), dtype=bool)
    for index in range(19):
        x = 147.86 - index * 2.54 - 125
        y = cy - 135
        guard |= (X[None, :] - x) ** 2 + (Y[:, None] - y) ** 2 <= 1.0 ** 2
    worst_tail = (float('inf'), None, None)
    for depth in sorted(set(np.round(np.append(np.arange(17.8, 18.841, .2), 18.84), 3))):
        solid = section(top, depth)
        for floor in (23.75, 24., 24.25):
            back_depth = floor - depth
            if 0 < back_depth < 14.5:
                solid |= section(bottom, back_depth)
        distance = distance_transform_edt(~solid) * .1
        minimum = float(distance[guard].min())
        if minimum < worst_tail[0]:
            worst_tail = (minimum, float(depth), int((guard & solid).sum()))
    minimum, depth, intersections = worst_tail
    print(f'{ref} solder-tail guard: minimum sampled XY clearance {minimum:.2f} mm at depth {depth:.2f} mm; {intersections} intersecting samples')
    if intersections:
        raise SystemExit('An illustrative solder-tail guard intersects the sampled shell.')
print('Nominal boxes only: actual sockets, mating pins, plugs, other parts, tolerances and case assembly remain unverified.')
