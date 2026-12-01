#!/usr/bin/env python3
"""Check visible KiCad silkscreen text and stroked graphics.

Run with KiCad's bundled Python. Filled logo polygons are not measured by this
check; inspect their minimum feature size and the eventual fabrication output.
"""
from pathlib import Path
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
board = pcbnew.LoadBoard(str(root / 'carrier_prototype.kicad_pcb'))
layers = (pcbnew.F_SilkS, pcbnew.B_SilkS)
items = [('board', x) for x in board.GetDrawings() if x.GetLayer() in layers]
for footprint in board.GetFootprints():
    ref = footprint.GetReference()
    items += [(ref, x) for x in footprint.GraphicalItems() if x.GetLayer() in layers]
    items += [(ref, x) for x in footprint.GetFields()
              if x.GetLayer() in layers and x.IsVisible()]

texts = strokes = filled_shapes = 0
for ref, item in items:
    if isinstance(item, (pcbnew.PCB_TEXT, pcbnew.PCB_FIELD)):
        height = pcbnew.ToMM(item.GetTextSize().y)
        thickness = pcbnew.ToMM(item.GetTextThickness())
        assert height >= 1.0 and thickness >= 0.15, (ref, item.GetText(), height, thickness)
        texts += 1
    elif isinstance(item, pcbnew.PCB_SHAPE):
        width = pcbnew.ToMM(item.GetWidth())
        if width:
            assert width >= 0.15, (ref, width)
            strokes += 1
        else:
            filled_shapes += 1

print(f'Visible silkscreen text: {texts} items, height >= 1.0 mm and stroke >= 0.15 mm.')
print(f'Stroked silkscreen shapes: {strokes} items, width >= 0.15 mm.')
print(f'Filled shapes not measured: {filled_shapes}; logo detail and printed result remain unverified.')
