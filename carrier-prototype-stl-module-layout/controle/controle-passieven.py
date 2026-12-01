#!/usr/bin/env python3
"""Check the provisional passive selections and LED geometry against saved files.

Run with KiCad's bundled Python. This checks internal consistency; the exact
physical components, their assembly and the housing fit are not verified.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
board = pcbnew.LoadBoard(str(root / 'carrier_prototype.kicad_pcb'))
fp = {f.GetReference(): f for f in board.GetFootprints()}
tree = ET.parse(root / 'controle/schema-netlijst.xml')
components = {c.get('ref'): c for c in tree.findall('./components/comp')}
expected = {
    'D1': ('Kingbright', 'APT2012CGCK'),
    'D2': ('Kingbright', 'APT2012SURCK'),
    'R1': ('YAGEO', 'RC0805FR-071KL'),
    'R2': ('YAGEO', 'RC0805FR-071KL'),
    'R3': ('YAGEO', 'RC0805FR-074K7L'),
    'R4': ('YAGEO', 'RC0805FR-074K7L'),
    'R7': ('YAGEO', 'RC0805FR-0710KL'),
    'R8': ('YAGEO', 'RC0805FR-0710KL'),
}
for ref, (manufacturer, mpn) in expected.items():
    component = components[ref]
    fields = {e.get('name'): e.text for e in component.findall('./fields/field')}
    for key, value in (('Manufacturer', manufacturer), ('MPN', mpn),
                       ('BOM_Choice', 'PROVISIONAL')):
        assert fields.get(key) == value, (ref, key, 'netlist')
        assert fp[ref].GetFieldText(key) == value, (ref, key, 'PCB')
    assert component.findtext('datasheet') == fp[ref].GetFieldText('Datasheet')

library = pcbnew.FootprintLoad(str(root / 'CarrierLocal.pretty'), 'LED_APT2012_0805')
assert library is not None
def pads(footprint):
    origin = footprint.GetPosition()
    result = {}
    for p in footprint.Pads():
        pos = p.GetPosition()
        result[p.GetNumber()] = (p.GetShape(),
            round(pcbnew.ToMM(p.GetSize().x), 4), round(pcbnew.ToMM(p.GetSize().y), 4),
            round(pcbnew.ToMM(pos.x - origin.x), 4), round(pcbnew.ToMM(pos.y - origin.y), 4))
    return result

nominal = {'1': (pcbnew.PAD_SHAPE_RECT, 1.25, 1.1, -1.175, 0.0),
           '2': (pcbnew.PAD_SHAPE_RECT, 1.25, 1.1, 1.175, 0.0)}
assert pads(library) == nominal, pads(library)
for ref, anode_net in (('D1', '/PWR_LED_A'), ('D2', '/STATUS_LED_A')):
    part = fp[ref]
    assert part.GetFPID().GetLibNickname() == 'CarrierLocal'
    assert part.GetFPID().GetLibItemName() == 'LED_APT2012_0805'
    assert pads(part) == nominal, (ref, pads(part))
    nets = {p.GetNumber(): p.GetNetname() for p in part.Pads()}
    assert nets == {'1': '/GND', '2': anode_net}, (ref, nets)
print('Eight provisional parts match schematic and PCB fields.')
print('Both LED footprints match the nominal library pattern; pin 1 is GND/cathode.')
print('This is not a physical fit, LED brightness or manufacturer fabrication approval.')
