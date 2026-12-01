#!/usr/bin/env python3
"""Compare OLED post path samples in temporary Bambu test slices only."""
from pathlib import Path
import argparse
import importlib.util
import sys

root = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('bambu_checks', root / 'controle/controle-bambu-gcode.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('with_posts', type=Path)
parser.add_argument('without_posts', type=Path)
args = parser.parse_args()
with_posts, without_posts = mod.layers(args.with_posts), mod.layers(args.without_posts)
for i, (gx, gy) in enumerate([(-12.315, 3.389), (-12.315, 30.059), (11.815, 3.389), (11.815, 30.059)], 1):
    cx, cy = 160.4669323 + gx, 130.0 + gy
    for z, half in ((3.0, 1.3), (4.8, .7), (5.6, .7)):
        box = (cx-half, cx+half, cy-half, cy+half)
        a = mod.rect_hits(with_posts[z], 'BOVEN', box)
        b = mod.rect_hits(without_posts[z], 'BOVEN', box)
        assert a > 0 and b == 0, (i, z, a, b)
        print(f'OLED post {i}, Z={z:g}: {a} paths, control without post {b}')
print('Test paths only: no print authorization, physical fit, strength or full mesh validation.')
