#!/usr/bin/env python3
"""Reproduce the *sampled bare-board only* check against the selected DIY STL.

Requires numpy and scipy. This is not a full assembled-case collision check.
The two STL parts are aligned by the assumptions documented in README.md.
"""
from pathlib import Path
import hashlib
import re
import struct
import numpy as np
from scipy.ndimage import distance_transform_edt
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

project = Path(__file__).resolve().parents[1]
case = project / 'referentie/ESP32-RF_DIY-PCB_enclosure.stl'
expected_hash = 'a9c22a854e6f68869058547cc4ca6112acfbfb29c95de714dcb602a6f42c2b6a'
if hashlib.sha256(case.read_bytes()).hexdigest() != expected_hash:
    raise SystemExit('STL differs from the measured reference; repeat alignment analysis.')
with case.open('rb') as f:
    f.read(80)
    count = struct.unpack('<I', f.read(4))[0]
dt = np.dtype([('normal', '<f4', (3,)), ('vertices', '<f4', (3, 3)), ('attr', '<u2')])
a = np.fromfile(case, dtype=dt, offset=84, count=count)
vertices, inverse = np.unique(np.round(a['vertices'].reshape(-1, 3).astype(float), 4), axis=0, return_inverse=True)
triangles = inverse.reshape(-1, 3)
r = np.concatenate((triangles[:, 0], triangles[:, 1], triangles[:, 2]))
c = np.concatenate((triangles[:, 1], triangles[:, 2], triangles[:, 0]))
graph = coo_matrix((np.ones(len(r), dtype=np.int8), (r, c)), shape=(len(vertices), len(vertices))).tocsr()
_, labels = connected_components(graph, directed=False)

def find_shell(expected_center_x, expected_height):
    matches = []
    for component in np.unique(labels):
        pts = vertices[labels == component]
        low, high = pts.min(axis=0), pts.max(axis=0)
        center_x = (low[0] + high[0]) / 2
        if abs(center_x - expected_center_x) < .02 and abs((high-low)[2] - expected_height) < .02 and abs((high-low)[0] - 56.9) < .02:
            matches.append(component)
    if len(matches) != 1:
        raise SystemExit(f'Expected exactly one shell near x={expected_center_x}; found {matches}')
    return triangles[labels[triangles[:, 0]] == matches[0]]

top = vertices[find_shell(160.4669, 22.5)].copy()
top[:, :, 0] -= 160.4669323
top[:, :, 1] -= 130
bottom = vertices[find_shell(99.5331, 14.5)].copy()
bottom[:, :, 0] = -(bottom[:, :, 0] - 99.5330677)
bottom[:, :, 1] -= 130
X = np.arange(-28.5, 28.5001, .1)
Y = np.arange(-37.3, 37.3001, .1)

def section(mesh, depth):
    dz = mesh[:, :, 2] - depth
    segments = []
    for v, d in zip(mesh, dz):
        points = []
        for i, j in ((0, 1), (1, 2), (2, 0)):
            if (d[i] < 0 <= d[j]) or (d[j] < 0 <= d[i]):
                points.append(v[i] + (v[j] - v[i]) * (-d[i] / (d[j] - d[i])))
        if len(points) == 2:
            segments.append(points)
    output = np.zeros((len(Y), len(X)), dtype=bool)
    if not segments:
        return output
    segments = np.asarray(segments); p, q = segments[:, 0, :], segments[:, 1, :]
    for i, y in enumerate(Y):
        select = ((p[:, 1] <= y) & (q[:, 1] > y)) | ((q[:, 1] <= y) & (p[:, 1] > y))
        pp, qq = p[select], q[select]
        if not len(pp):
            continue
        xs = np.sort(pp[:, 0] + (qq[:, 0] - pp[:, 0]) * (y - pp[:, 1]) / (qq[:, 1] - pp[:, 1]))
        if len(xs) % 2:
            raise RuntimeError(f'Ambiguous section at depth={depth:.3f}, y={y:.3f}; cannot claim clearance')
        for left, right in zip(xs[::2], xs[1::2]):
            output[i] |= (X >= left) & (X <= right)
    return output

# Read the actual rectangle and guard against silently analyzing an unrelated board.
s = (project / 'carrier_prototype.kicad_pcb').read_text()
segments = []
for m in re.finditer(r'(?ms)^\t\(gr_line\n(.*?)^\t\)', s):
    block = m.group(1)
    if '(layer "Edge.Cuts")' not in block:
        continue
    start = re.search(r'\(start\s+([-\d.]+)\s+([-\d.]+)\)', block)
    end = re.search(r'\(end\s+([-\d.]+)\s+([-\d.]+)\)', block)
    segments.append(tuple(float(v) for v in (*start.groups(), *end.groups())))
if len(segments) != 4:
    raise SystemExit('This checker supports exactly four straight board edges.')
points = [(x1, y1) for x1, y1, _, _ in segments] + [(x2, y2) for _, _, x2, y2 in segments]
xmin, xmax = min(p[0] for p in points), max(p[0] for p in points)
ymin, ymax = min(p[1] for p in points), max(p[1] for p in points)
corners = {(xmin, ymin), (xmin, ymax), (xmax, ymin), (xmax, ymax)}
if set(points) != corners or any(x1 != x2 and y1 != y2 for x1, y1, x2, y2 in segments):
    raise SystemExit('Board outline is not the expected rectangle.')
if not re.search(r'\(general\s+\(thickness\s+1\.6\)', s):
    raise SystemExit('Board thickness differs from the assumed 1.6 mm.')

union = np.zeros((len(Y), len(X)), dtype=bool)
for depth in np.arange(15.9, 18.51, .2):
    union |= section(top, depth)
    for floor_depth in (23.75, 24.0, 24.25):
        local_depth = floor_depth - depth
        if 0 < local_depth < 14.5:
            union |= section(bottom, local_depth)
clearance = distance_transform_edt(~union) * .1
selected = (X[None, :] >= xmin-125) & (X[None, :] <= xmax-125) & (Y[:, None] >= ymin-135) & (Y[:, None] <= ymax-135)
violations = int((selected & (clearance < .5)).sum())
print(f'Board: {xmax-xmin:.2f} x {ymax-ymin:.2f} mm, thickness 1.6 mm')
print(f'XY samples within board: {selected.sum()}, samples with less than 0.5 mm planar clearance: {violations}')
print('Assumptions: board front at depth 16.2 mm; two-shell alignment and floor depth 24.0 +/- 0.25 mm; XY step 0.1 mm, depth step 0.2 mm.')
print('Only the bare board is checked; this does not verify components, holes, openings, fasteners or assembly.')
if violations:
    raise SystemExit(1)
