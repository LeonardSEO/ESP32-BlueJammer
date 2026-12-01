#!/usr/bin/env python3
"""Check the tentative Samtec socket data against the saved design.

Run with KiCad's Python. This does not check the actual devboard's mating pins,
the manufactured holes or the closed enclosure.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
board = pcbnew.LoadBoard(str(root / 'carrier_prototype.kicad_pcb'))
footprints = {f.GetReference(): f for f in board.GetFootprints()}
tree = ET.parse(root / 'controle/schema-netlijst.xml')
components = {c.get('ref'): c for c in tree.findall('./components/comp')}
library = pcbnew.FootprintLoad(str(root / 'CarrierLocal.pretty'), 'DevKit_PinSocket_1x19')
assert library is not None

def pad_geometry(f):
    result = {}
    for p in f.Pads():
        drill, size = p.GetDrillSize(), p.GetSize()
        result[p.GetNumber()] = (round(pcbnew.ToMM(drill.x), 3), round(pcbnew.ToMM(drill.y), 3),
                                 round(pcbnew.ToMM(size.x), 3), round(pcbnew.ToMM(size.y), 3),
                                 p.GetAttribute())
    return result

expected = {str(n): (1.04, 1.04, 1.7, 1.7, pcbnew.PAD_ATTRIB_PTH) for n in range(1, 20)}
assert pad_geometry(library) == expected, 'Local footprint drill or copper dimensions differ.'
lines = [x for x in library.GraphicalItems()
         if isinstance(x, pcbnew.PCB_SHAPE) and x.GetLayer() == pcbnew.F_Fab]
points = [(pcbnew.ToMM(p.x), pcbnew.ToMM(p.y))
          for x in lines for p in (x.GetStart(), x.GetEnd())]
assert len(lines) == 5
assert (min(p[0] for p in points), max(p[0] for p in points),
        min(p[1] for p in points), max(p[1] for p in points)) == (-1.205, 1.205, -1.525, 47.245)
for ref in ('J1', 'J2'):
    f = footprints[ref]
    assert f.GetFPID().GetLibNickname() == 'CarrierLocal'
    assert f.GetFPID().GetLibItemName() == 'DevKit_PinSocket_1x19'
    assert pad_geometry(f) == expected, ref
    body_lines = [x for x in f.GraphicalItems()
                  if isinstance(x, pcbnew.PCB_SHAPE) and x.GetLayer() == pcbnew.F_Fab]
    body_points = [(round(pcbnew.ToMM(p.x), 3), round(pcbnew.ToMM(p.y), 3))
                   for x in body_lines for p in (x.GetStart(), x.GetEnd())]
    y = 102.1 if ref == 'J1' else 127.5
    assert len(body_lines) == 5
    assert (min(p[0] for p in body_points), max(p[0] for p in body_points),
            min(p[1] for p in body_points), max(p[1] for p in body_points)) == (
                100.615, 149.385, round(y - 1.205, 3), round(y + 1.205, 3)), ref
    c = components[ref]
    fields = {e.get('name'): e.text for e in c.findall('./fields/field')}
    for key, value in (('Manufacturer', 'Samtec'), ('MPN', 'SSW-119-01-G-S'),
                       ('BOM_Choice', 'PROVISIONAL')):
        assert fields.get(key) == value and f.GetFieldText(key) == value, (ref, key)
    assert c.findtext('datasheet') == f.GetFieldText('Datasheet')
print('J1/J2 and local library: 38 plated 1.04 mm holes; 1.70 mm copper pads.')
print('Local F.Fab body: 48.77 x 2.41 mm; fields match the tentative Samtec part.')
print('The separate 3D model is an envelope; actual mating pins and fit remain unverified.')
