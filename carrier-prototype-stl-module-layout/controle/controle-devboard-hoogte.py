#!/usr/bin/env python3
"""Illustrative DevKit/module height study for the selected DIY shell.

The 32U USB-C board is NOT selected; this combines an Espressif DevKitC V4
reference outline with a nominal WROOM-32U module and assumed placement.
It checks sampled boxes against the original shell, not a physical assembly,
USB connector/plug, OLED, antenna, tolerances, modified shell or pin mapping.
Requires numpy and scipy, like controle-passing.py.
"""
from pathlib import Path
from functools import lru_cache
import re
import runpy
import numpy as np
from scipy.ndimage import distance_transform_edt

root = Path(__file__).resolve().parents[1]
board = (root / 'carrier_prototype.kicad_pcb').read_text()
positions = {}
for block in re.findall(r'(?ms)^\t\(footprint "CarrierLocal:DevKit_PinSocket_1x19"\n(.*?)^\t\)', board):
    ref = re.search(r'\(property "Reference" "(J[12])"', block)
    at = re.search(r'\(at\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\)', block)
    if ref and at:
        positions[ref.group(1)] = tuple(float(v) for v in at.groups())
if positions != {'J1': (147.86, 102.1, -90.), 'J2': (147.86, 127.5, -90.)}:
    raise SystemExit('Socket position changed; reassess placement assumptions.')
scad = (root / 'behuizing-vepando-concept.scad').read_text()
if 'steun_boven_z = 6.2;' not in scad or 'samenstelling_bodem_diepte = 24.0;' not in scad:
    raise SystemExit('Mounting depth changed; reassess the study.')
e = runpy.run_path(str(root / 'controle/controle-passing.py'))
X, Y, section, top, bottom = (e[k] for k in ('X', 'Y', 'section', 'top', 'bottom'))

# Espressif's 48.26 x 27.94 mm DevKitC V4 outline on our matched 2x19 rows;
# WROOM-32U: 19.2 x 18.0 x 3.2 mm. The assumed position aligns its outer
# edge with the non-USB end of the board; a different USB-C board may differ.
# 1.6 mm board thickness is an unverified example, not in the dimension drawing.
x_center, y_center = 125.0, 114.8
pcb_area = ((X[None, :] >= x_center - 24.13 - 125) &
            (X[None, :] <= x_center + 24.13 - 125) &
            (Y[:, None] >= y_center - 13.97 - 135) &
            (Y[:, None] <= y_center + 13.97 - 135))
module_area = ((X[None, :] >= x_center + 24.13 - 19.2 - 125) &
               (X[None, :] <= x_center + 24.13 - 125) &
               (Y[:, None] >= y_center - 9.0 - 135) &
               (Y[:, None] <= y_center + 9.0 - 135))

@lru_cache(maxsize=None)
def shell_at(depth):
    solid = section(top, depth)
    for floor in (23.75, 24.0, 24.25):
        local_depth = floor - depth
        if 0 < local_depth < 14.5:
            solid |= section(bottom, local_depth)
    return solid

def check_volume(name, area, near, far):
    depths = np.arange(near + .001, far, .1)
    if not len(depths):
        raise SystemExit('Invalid or too-thin sample volume.')
    intersections = []
    for d in depths:
        d = round(float(d), 4)
        idx = np.argwhere(area & shell_at(d))
        if len(idx):
            intersections.append((d, len(idx), float(X[idx[0, 1]]), float(Y[idx[0, 0]])))
    if intersections:
        witness = intersections[0]
        print(f'  {name}: OVERLAP at {len(intersections)} sampled depths; first '
              f'depth {witness[0]:.3f} mm, sample xy ({witness[2]:.1f}, {witness[3]:.1f}) mm')
    else:
        print(f'  {name}: no sampled shell overlap')
    return bool(intersections)

print('\nApproximate assembly: carrier front depth 16.20 mm, example DevKit PCB thickness 1.60 mm,')
print('WROOM-32U body 19.20 x 18.00 x 3.20 mm, 0.1 mm XY and 0.1 mm depth steps.')
print('Stack height is the distance from the carrier top to the devboard underside.')
scenarios = [
    ('Existing SSW + example TSW header fully seated', 8.51 + 2.54),
    ('Alternative SLW + example TSW header, Samtec mated height', 10.03),
    ('Alternative SLW + matching MTLW-119-06-L-S-125, Samtec mated height', 6.35),
    ('Mill-Max 834 pass-through + example TSW header fully seated', 3.30 + 2.54),
]
for label, stack in scenarios:
    dev_bottom = 16.2 - stack
    dev_top = dev_bottom - 1.6
    module_top = dev_top - 3.2
    print(f'{label}: stack {stack:.2f} mm, module top depth {module_top:.2f} mm')
    check_volume('devboard PCB', pcb_area, dev_top, dev_bottom)
    check_volume('assumed WROOM-32U envelope', module_area, module_top, dev_top)
print('\nSLW socket-body and tail-envelope study at the same socket centres:')
for ref, cy in [('J1', 102.1), ('J2', 127.5)]:
    body = ((X[None, :] >= -24.13) & (X[None, :] <= 24.13) &
            (Y[:, None] >= cy - 135 - 1.27) & (Y[:, None] <= cy - 135 + 1.27))
    tail_guards = np.zeros((len(Y), len(X)), dtype=bool)
    for i in range(19):
        x = 147.86 - i * 2.54 - 125
        y = cy - 135
        tail_guards |= (X[None, :] - x)**2 + (Y[:, None] - y)**2 <= 1.0**2
    for label, area, near, far in [('nominal body', body, 11.63, 16.20),
                                   ('1 mm radius tail guards', tail_guards, 17.80, 19.12)]:
        minimum = float('inf')
        witness_depth = None
        intersections = 0
        for depth in sorted(set(np.round(np.append(np.arange(near, far, .2), far), 4))):
            solid = shell_at(float(depth))
            count = int((area & solid).sum())
            intersections += count
            distance = float((distance_transform_edt(~solid) * .1)[area].min())
            if distance < minimum:
                minimum, witness_depth = distance, depth
        print(f'  {ref} {label}: {intersections} intersecting XY samples across depths; '
              f'min sampled XY clearance {minimum:.2f} mm at depth {witness_depth:.2f} mm')
print('\nMill-Max 834 body, socket tails and example 5.84 mm long TSW mating pins:')
for ref, cy in [('J1', 102.1), ('J2', 127.5)]:
    body = ((X[None, :] >= -24.13) & (X[None, :] <= 24.13) &
            (Y[:, None] >= cy - 135 - 1.27) & (Y[:, None] <= cy - 135 + 1.27))
    guards = np.zeros((len(Y), len(X)), dtype=bool)
    for i in range(19):
        x = 147.86 - i * 2.54 - 125
        y = cy - 135
        guards |= (X[None, :] - x)**2 + (Y[:, None] - y)**2 <= 1.0**2
    # 3.30 mm socket above the carrier; 2.03 mm tails. For a 5.84 mm
    # example mating pin, 5.84 - 3.30 - 1.60 = 0.94 mm extends below the PCB.
    for label, area, near, far in [('nominal body', body, 12.90, 16.20),
                                   ('1 mm radius tail and mating pin guards', guards, 17.80, 18.74)]:
        minimum = float('inf')
        witness_depth = None
        intersections = 0
        for depth in sorted(set(np.round(np.append(np.arange(near, far, .2), far), 4))):
            solid = shell_at(float(depth))
            intersections += int((area & solid).sum())
            distance = float((distance_transform_edt(~solid) * .1)[area].min())
            if distance < minimum:
                minimum, witness_depth = distance, depth
        print(f'  {ref} {label}: {intersections} intersecting XY samples across depths; '
              f'min sampled XY clearance {minimum:.2f} mm at depth {witness_depth:.2f} mm')
print('An overlap indicates a conflict only for these assumptions. No overlap is not a fit guarantee.')
print('Exact USB-C devboard, mating pins, connectors, display, antenna, tolerances and closed case remain unverified.')
