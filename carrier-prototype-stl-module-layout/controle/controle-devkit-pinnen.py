#!/usr/bin/env python3
"""Check every carrier DevKit socket pad and its assumed V4 position.

Run with KiCad's bundled Python. This checks the carrier against its saved
netlist and intended positions; it cannot identify or test a physical DevKit.
The reference pin names are from Espressif's micro-USB DevKitC V4 guide.
"""
from pathlib import Path
import math
import xml.etree.ElementTree as ET
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
board = pcbnew.LoadBoard(str(root / 'carrier_prototype.kicad_pcb'))
tree = ET.parse(root / 'controle/schema-netlijst.xml')
netlist = {}
for net in tree.findall('./nets/net'):
    for node in net.findall('node'):
        netlist[(node.get('ref'), node.get('pin'))] = net.get('name')

# These names describe the referenced devboard, not universally interchangeable
# 38-pin USB-C boards. Carrier J1/J2 correspond to Espressif J2/J3 respectively.
names = {
    'J1': ('3V3', 'EN', 'VP', 'VN', 'IO34', 'IO35', 'IO32', 'IO33', 'IO25',
           'IO26', 'IO27', 'IO14', 'IO12', 'GND', 'IO13', 'D2', 'D3', 'CMD', '5V'),
    'J2': ('GND', 'IO23', 'IO22', 'TX', 'RX', 'IO21', 'GND', 'IO19', 'IO18',
           'IO5', 'IO17', 'IO16', 'IO4', 'IO0', 'IO2', 'IO15', 'D1', 'D0', 'CLK'),
}
connected = {
    ('J1', 1): '/V3V3', ('J1', 2): '/RESET_EN', ('J1', 9): '/USER_IO25',
    ('J1', 10): '/MODE_IO26', ('J1', 11): '/STATUS_IO27', ('J1', 14): '/GND',
    ('J2', 1): '/GND', ('J2', 3): '/OLED_SCL', ('J2', 6): '/OLED_SDA',
    ('J2', 14): '/BOOT_IO0',
}
footprints = {f.GetReference(): f for f in board.GetFootprints()}
for ref, y in (('J1', 102.1), ('J2', 127.5)):
    pads = list(footprints[ref].Pads())
    if len(pads) != 19 or {p.GetNumber() for p in pads} != {str(n) for n in range(1, 20)}:
        raise SystemExit(f'{ref} does not contain exactly pads 1–19.')
    for p in sorted(pads, key=lambda a: int(a.GetNumber())):
        n = int(p.GetNumber())
        pos = p.GetPosition()
        x_actual, y_actual = pcbnew.ToMM(pos.x), pcbnew.ToMM(pos.y)
        x_expected = 147.86 - (n - 1) * 2.54
        if math.hypot(x_actual - x_expected, y_actual - y) > .001:
            raise SystemExit(f'{ref}.{n}: pad position changed; reassess header fit.')
        actual = p.GetNetname()
        schematic = netlist.get((ref, str(n)))
        expected = connected.get((ref, n))
        if expected is None:
            if not (actual.startswith('unconnected-') and schematic and schematic.startswith('unconnected-')):
                raise SystemExit(f'{ref}.{n}: expected no carrier connection, got PCB={actual}, schema={schematic}')
        elif actual != expected or schematic != expected:
            raise SystemExit(f'{ref}.{n}: expected {expected}, got PCB={actual}, schema={schematic}')
        print(f'{ref}.{n:02d} expected {names[ref][n-1]:5s} -> {expected or "not connected"}')
print('All 38 pad numbers, row positions and schematic/PCB net assignments match the intended carrier.')
print('The physical USB-C devboard pinout and dimensions are not verified by this check.')
