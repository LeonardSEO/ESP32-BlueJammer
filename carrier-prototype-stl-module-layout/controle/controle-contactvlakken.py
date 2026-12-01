#!/usr/bin/env python3
"""Check a nominal contact-plane witness in the unmodified DIY case STL.

This supplements, but does not replace, the 3D shell-overlap sampling. It
assumes the existing XY registration and rotation and does not prove that the
physical enclosure closes at this depth. Requires NumPy, SciPy and OpenCV.
"""
from pathlib import Path
import cv2
import numpy as np

root = Path(__file__).resolve().parents[1]
source = root / 'controle/controle-passing.py'
env = {'__file__': str(source), '__name__': '_case_geometry'}
prefix = source.read_text().split('# Read the actual rectangle and guard', 1)[0]
exec(compile(prefix, str(source), 'exec'), env)
top, bottom, section = (env[k] for k in ('top', 'bottom', 'section'))

def planar_triangles(mesh, depth, expected_normal):
    faces = mesh[(np.ptp(mesh[:, :, 2], axis=1) < 1e-5) &
                 (np.abs(mesh[:, 0, 2] - depth) < 1e-4)]
    if not len(faces):
        raise SystemExit(f'Expected planar faces missing at {depth:.4f} mm')
    cross = np.cross(faces[:, 1] - faces[:, 0], faces[:, 2] - faces[:, 0])[:, 2]
    if np.any(expected_normal * cross <= 0):
        raise SystemExit(f'Unexpected face orientation at {depth:.4f} mm')
    return faces

def projected_mask(triangles):
    # 0.05 mm cells over the same centred XY bounds used by the shell study.
    result = np.zeros((1493, 1141), dtype=np.uint8)
    for tri in triangles:
        xy = np.rint((tri[:, :2] - [-28.5, -37.3]) / .05).astype(np.int32)
        cv2.fillPoly(result, [xy], 1)
    return result

top_z, floor_z = 22.5, 1.46
upper_rim = planar_triangles(top, top_z, +1)
inner_floor = planar_triangles(bottom, floor_z, -1)
rim_mask, floor_mask = projected_mask(upper_rim), projected_mask(inner_floor)
overlap = rim_mask & floor_mask
# Removing a 0.1 mm boundary band is only an XY sensitivity check, not a
# tolerance proof. It excludes grid-only contacts at the polygon boundaries.
interior = cv2.erode(overlap, np.ones((5, 5), np.uint8))
if int(interior.sum()) < 40000:
    raise SystemExit('Too little projected interior contact; review the alignment.')
nominal = top_z + floor_z
print(f'Rim plane: top local Z={top_z:.2f} mm; inner floor plane: bottom local Z={floor_z:.2f} mm')
print(f'Projected common area: about {overlap.sum()*.05**2:.1f} mm²; after 0.1 mm XY erosion: {interior.sum()*.05**2:.1f} mm²')
print(f'Coplanar witness under the assumed registration: outer depth {nominal:.2f} mm')
print(f'At 24.00 mm assumed outer depth, these opposing planes are {(24.0-nominal):.2f} mm apart')

# The earlier 0.05 mm depth sampling can skip a shallow penetration. Take a
# separate section halfway through the predicted 0.01 mm overlap at 23.95.
near_floor, witness_z = 23.95, 22.495
hits = int((section(top, witness_z) & section(bottom, near_floor - witness_z)).sum())
if not hits:
    raise SystemExit('Expected shallow overlap witness was not found')
reference_hits = int((section(top, witness_z) & section(bottom, nominal - witness_z)).sum())
if reference_hits:
    raise SystemExit('Unexpected overlap at the same section at nominal contact depth')
print(f'At outer depth 23.95 mm and Z={witness_z:.3f} mm: {hits} overlapping 0.1 mm XY samples')
print(f'At {nominal:.2f} mm and the same Z: {reference_hits} overlapping XY samples')

# Cover the whole height range in which the source shells could overlap at
# this candidate depth. This still samples; it cannot detect every collision.
sampled_hits = 0
sampled_depths = []
for z in np.arange(9.475, 22.5, .05):
    local = nominal - z
    if not 0 < local < 14.5:
        continue
    count = int((section(top, float(z)) & section(bottom, float(local))).sum())
    sampled_hits += count
    if count:
        sampled_depths.append(float(z))
print(f'Candidate {nominal:.2f} mm: {sampled_hits} overlaps across 9.475–22.475 mm depth samples')
if sampled_hits:
    raise SystemExit(f'Sampled source-shell collision at Z={sampled_depths[0]:.3f} mm; review candidate')
print('Planar witness and sampled sections only: not a full collision, closure, hardware or physical print test.')
