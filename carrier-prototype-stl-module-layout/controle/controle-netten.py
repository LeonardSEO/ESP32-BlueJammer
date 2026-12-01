#!/usr/bin/env python3
"""Check the project's critical pads against its saved KiCad netlist and via audit.
Run with KiCad's bundled Python, which provides the pcbnew module.
This verifies internal consistency, not the physical ESP32 or OLED pinouts.
"""
from pathlib import Path
import json
import xml.etree.ElementTree as ET
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
board = pcbnew.LoadBoard(str(root/'carrier_prototype.kicad_pcb'))
tree = ET.parse(root/'controle/schema-netlijst.xml')
netlist = {}
for net in tree.findall('./nets/net'):
    for node in net.findall('node'):
        netlist[(node.get('ref'),node.get('pin'))] = net.get('name')
expected = {
    ('J1','1'):'/V3V3', ('J1','9'):'/USER_IO25', ('J1','10'):'/MODE_IO26',
    ('J1','11'):'/STATUS_IO27', ('J1','14'):'/GND', ('J2','1'):'/GND',
    ('J2','3'):'/OLED_SCL', ('J2','6'):'/OLED_SDA', ('J3','1'):'/V3V3',
    ('J3','2'):'/GND', ('J3','3'):'/OLED_SCL', ('J3','4'):'/OLED_SDA',
    ('J4','1'):'/GND', ('J4','2'):'/MODE_IO26', ('R3','1'):'/V3V3',
    ('R3','2'):'/OLED_SCL', ('R4','1'):'/V3V3', ('R4','2'):'/OLED_SDA',
    ('SW2','1'):'/USER_IO25', ('SW2','2'):'/GND',
    ('J1','2'):'/RESET_EN', ('J2','14'):'/BOOT_IO0', ('J5','1'):'/GND',
    ('J5','2'):'/RESET_EN', ('J5','3'):'/BOOT_IO0',
}
footprints = {f.GetReference():f for f in board.GetFootprints()}
for (ref, number), net in expected.items():
    assert netlist.get((ref, number)) == net, ((ref, number), 'netlist', netlist.get((ref,number)))
    pads = [p for p in footprints[ref].Pads() if p.GetNumber()==number]
    assert pads and all(p.GetNetname()==net for p in pads), ((ref,number), 'board pads')
for key, net in {('SW3','1'):'/RESET_EN',('SW3','2'):'/GND',('SW4','1'):'/BOOT_IO0',('SW4','2'):'/GND'}.items():
    assert netlist.get(key)==net, (key,'offboard switch net')
assert netlist[('J1','19')].startswith('unconnected-')
assert next(p for p in footprints['J1'].Pads() if p.GetNumber()=='19').GetNetname().startswith('unconnected-')
# The provisional SKHHDTA010 uses two internally joined contacts per row.
# Its published mounting pattern is 6.5 x 4.5 mm with four 1.0 mm holes.
switch = footprints['SW2']
assert switch.GetFPID().GetLibNickname() == 'CarrierLocal'
assert switch.GetFPID().GetLibItemName() == 'SW2_SKHHDTA010'
assert switch.GetFieldText('MPN') == 'SKHHDTA010'
actual_switch_pads = set()
for pad in switch.Pads():
    position = pad.GetPosition()
    actual_switch_pads.add((pad.GetNumber(), round(pcbnew.ToMM(position.x), 2),
                            round(pcbnew.ToMM(position.y), 2),
                            round(pcbnew.ToMM(pad.GetDrillSize().x), 2)))
assert actual_switch_pads == {('1',129.65,130.9,1.0), ('1',136.15,130.9,1.0),
                              ('2',129.65,135.4,1.0), ('2',136.15,135.4,1.0)}
expected_vias = {(round(v['x'],3), round(v['y'],3), v['net']) for v in json.loads((root/'controle/verwachte-vias.json').read_text())}
actual_vias = set()
for t in board.GetTracks():
    if isinstance(t, pcbnew.PCB_VIA):
        p = t.GetPosition()
        actual_vias.add((round(pcbnew.ToMM(p.x),3), round(pcbnew.ToMM(p.y),3), t.GetNetname()))
assert actual_vias == expected_vias, ('via difference', actual_vias ^ expected_vias)
# Conservative planar clearance: the proposed non-conductive 4.8 mm posts
# must not overlap any other exposed rear-side pad or via bounding circle.
import math
holes = {'H1':(104.,132.5),'H2':(146.,132.5),'H5':(120.5,159.),'H6':(129.5,159.)}
for ref,(x,y) in holes.items():
    p = footprints[ref].GetPosition()
    assert math.hypot(pcbnew.ToMM(p.x)-x,pcbnew.ToMM(p.y)-y)<.001, (ref,'hole shifted')
    for f in board.GetFootprints():
        if f.GetReference().startswith('H'):continue
        for pad in f.Pads():
            if not pad.GetLayerSet().Contains(pcbnew.B_Cu):continue
            b=pad.GetBoundingBox()
            left,top,right,bottom=(pcbnew.ToMM(v) for v in (b.GetLeft(),b.GetTop(),b.GetRight(),b.GetBottom()))
            d=math.hypot(max(left-x,0,x-right),max(top-y,0,y-bottom))
            assert d>=2.4, (ref,'rear pad overlaps support',f.GetReference(),pad.GetNumber(),d)
    for track in board.GetTracks():
        if isinstance(track,pcbnew.PCB_VIA):
            pos=track.GetPosition();radius=pcbnew.ToMM(track.GetWidth(pcbnew.B_Cu))/2
            d=math.hypot(pcbnew.ToMM(pos.x)-x,pcbnew.ToMM(pos.y)-y)-radius
            assert d>=2.4, (ref,'via overlaps support',d)
print('Support study: no 4.8 mm support disc overlaps any other backside pad bounding box or via.')
# Header envelopes in controle-headers.py depend on these placement coordinates.
for ref, (x, y) in {'J3':(121.5,131.5),'J4':(115.,131.4),'J5':(141.5,131.1)}.items():
    p=footprints[ref].GetPosition()
    assert math.hypot(pcbnew.ToMM(p.x)-x,pcbnew.ToMM(p.y)-y)<.001, (ref,'header shifted')
# Two illustrative module bodies, 15 x 30 mm, beneath the board. The 0.5 mm
# planar margin around backside pads does not prove component height or cable fit.
for cx in (-15.3,15.3):
    x1,x2=125+cx-7.5,125+cx+7.5
    y1,y2=135+4.5,135+34.5
    for f in board.GetFootprints():
        if f.GetReference().startswith('H'):continue
        for pad in f.Pads():
            if not pad.GetLayerSet().Contains(pcbnew.B_Cu):continue
            b=pad.GetBoundingBox()
            left,top,right,bottom=(pcbnew.ToMM(v) for v in (b.GetLeft(),b.GetTop(),b.GetRight(),b.GetBottom()))
            overlaps=(left-.5<x2 and right+.5>x1 and top-.5<y2 and bottom+.5>y1)
            assert not overlaps, (cx,'module envelope near backside pad',f.GetReference(),pad.GetNumber())
    for ref,(x,y) in holes.items():
        dx=max(x1-x,0,x-x2);dy=max(y1-y,0,y-y2)
        assert math.hypot(dx,dy)>=2.9, (cx,'module envelope near support',ref)
print('Module study: illustrative 15 x 30 mm outlines clear rear pad bounds and active supports by 0.5 mm or more.')

print(f'Internal netlist/PCB mapping: {len(expected)} critical pins agree; 5V header pin is unconnected.')
print(f'Via net comparison: {len(actual_vias)} positions and net names agree.')
print('SW2: four nominal 1.0 mm holes in the 6.5 x 4.5 mm pattern; contact rows agree with the provisional part.')
print('The physical DevKit revision, its pinout, and the OLED connector order still require checking.')
