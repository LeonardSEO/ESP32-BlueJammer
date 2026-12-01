#!/usr/bin/env python3
"""Sample logo regions in the doorsteek B.SilkS Gerber; not a DFM sign-off.

Requires the existing Python packages NumPy and OpenCV (cv2). The script checks
only this export's eleven filled logo regions. It intentionally fails closed if
its simple polygon parser encounters an unsupported Gerber construction.
"""
from pathlib import Path
import re
import cv2
import numpy as np

root = Path(__file__).resolve().parents[1]
path = root / 'controle/gerber-doorsteek/carrier_doorsteek-B_Silkscreen.gbo'
text = path.read_text()
assert '%FSLAX46Y46*%' in text and '%MOMM*%' in text
assert text.count('%LPD*%') == 1 and '%LPC*%' not in text
regions = re.findall(r'G36\*(.*?)G37\*', text, re.S)
assert len(regions) == 11, 'Expected exactly the eleven filled logo regions.'
paths = []
for region in regions:
    tokens = [x.strip() for x in region.split('*') if x.strip()]
    coords = []
    start_count = 0
    for token in tokens:
        if token == 'G01':
            continue
        match = re.fullmatch(r'X(-?\d+)Y(-?\d+)D0([12])', token)
        assert match, f'Unsupported logo-region command: {token}'
        x, y, op = match.groups()
        if op == '2':
            start_count += 1
            assert not coords, 'Multiple subpaths are not supported.'
        else:
            assert coords, 'Region has no initial move.'
        coords.append((int(x) / 1e6, -int(y) / 1e6))
    assert start_count == 1 and len(coords) >= 4 and coords[0] == coords[-1]
    paths.append(np.array(coords))

# Millimetres in the PCB coordinate system; a 1 mm margin encloses the logo.
origin = np.array([109.0, 103.6])
for path_points in paths:
    assert np.all(path_points >= origin) and np.all(path_points <= origin + [32, 10])

def components(mask):
    count, labels, _, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    return count - 1, labels

def retained_parts(before_labels, after_labels, count):
    # Each original component must remain one connected component after opening.
    return [len(np.unique(after_labels[before_labels == i][after_labels[before_labels == i] != 0]))
            for i in range(1, count + 1)]

for resolution in (0.01, 0.005):
    width = round(32 / resolution) + 1
    height = round(10 / resolution) + 1
    ink = np.zeros((height, width), dtype=np.uint8)
    for points in paths:
        pixels = np.rint((points - origin) / resolution).astype(np.int32)
        cv2.fillPoly(ink, [pixels], 255)
    kernel_size = round(0.15 / resolution)
    if kernel_size % 2 == 0:
        kernel_size += 1
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size))
    opened = cv2.morphologyEx(ink, cv2.MORPH_OPEN, kernel)
    background = 255 - ink
    opened_background = cv2.morphologyEx(background, cv2.MORPH_OPEN, kernel)
    n_ink, labels_ink = components(ink)
    n_open_ink, labels_open_ink = components(opened)
    n_void, labels_void = components(background)
    n_open_void, labels_open_void = components(opened_background)
    ink_parts = retained_parts(labels_ink, labels_open_ink, n_ink)
    void_parts = retained_parts(labels_void, labels_open_void, n_void)
    assert n_ink == n_open_ink == 11 and ink_parts == [1] * n_ink, (resolution, ink_parts)
    assert n_void == n_open_void == 6 and void_parts == [1] * n_void, (resolution, void_parts)
    assert not np.any((opened > 0) & (ink == 0))
    removed = np.count_nonzero((ink > 0) & (opened == 0))
    percent = 100 * removed / np.count_nonzero(ink)
    print(f'{resolution:.3f} mm/pixel: 11/11 ink components and 6/6 background components remain connected; '
          f'{percent:.3f}% of foreground pixels removed by opening.')
print('Only topology at the sampled resolutions was tested; minimum detail width, clipping,')
print('ink spread, actual silkscreen production and the full board require further review.')
