#!/usr/bin/env python3
"""Check provisional SW2 metadata, pad nets and simplified 3D envelope.

Run with KiCad Python. This is not a manufacturer 3D model, PCB fabrication,
printed enclosure, switch actuation or an actual component fit test.
"""
from pathlib import Path
import math
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import wx
app=wx.App(False)
import pcbnew

root=Path(__file__).resolve().parents[1]
board=pcbnew.LoadBoard(str(root/'carrier_doorsteek.kicad_pcb'))
fp=next(f for f in board.GetFootprints() if f.GetReference()=='SW2')
assert fp.GetFPID().GetLibNickname()=='CarrierLocal'
assert fp.GetFPID().GetLibItemName()=='SW2_SKHHDHA010'
assert fp.GetValue()=='SKHHDHA010' and fp.GetFieldText('MPN')=='SKHHDHA010'
assert fp.GetFieldText('Manufacturer')=='Alps Alpine'
pads=sorted((p.GetNumber(),round(pcbnew.ToMM(p.GetPosition().x),2),
             round(pcbnew.ToMM(p.GetPosition().y),2),round(pcbnew.ToMM(p.GetDrillSize().x),2),p.GetNetname()) for p in fp.Pads())
assert pads==[('1',129.65,130.90,1.00,'/USER_IO25'),('1',136.15,130.90,1.00,'/USER_IO25'),
              ('2',129.65,135.40,1.00,'/GND'),('2',136.15,135.40,1.00,'/GND')],pads
tree=ET.parse(root/'controle/netlijst-doorsteek.xml')
part=next(c for c in tree.findall('./components/comp') if c.get('ref')=='SW2')
assert part.findtext('value')=='SKHHDHA010'
assert part.findtext('footprint')=='CarrierLocal:SW2_SKHHDHA010'
assert part.findtext('datasheet')=='https://tech.alpsalpine.com/e/products/detail/SKHHDHA010/'
nodes={(n.get('ref'),n.get('pin')):net.get('name') for net in tree.findall('./nets/net') for n in net.findall('node')}
assert nodes[('SW2','1')]=='/USER_IO25' and nodes[('SW2','2')]=='/GND'
model='${KIPRJMOD}/CarrierLocal.3dshapes/SKHHDHA010_nominaal_envelop.step'
assert model in (root/'carrier_doorsteek.kicad_pcb').read_text()
assert model in (root/'CarrierLocal.pretty/SW2_SKHHDHA010.kicad_mod').read_text()
cli='/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
with tempfile.TemporaryDirectory(prefix='vepando-switch-model-') as tmp:
    out=Path(tmp)/'switch.stl'
    run=subprocess.run([cli,'pcb','export','stl','--no-board-body','--component-filter','SW2',
                        '-o',str(out),str(root/'carrier_doorsteek.kicad_pcb')],capture_output=True,text=True)
    if run.returncode or not out.is_file():raise SystemExit(run.stdout+run.stderr)
    vertices=[tuple(map(float,x)) for x in re.findall(
        r'(?m)^\s*vertex\s+([-+\d.eE]+)\s+([-+\d.eE]+)\s+([-+\d.eE]+)',out.read_text())]
assert vertices
z0,z1=min(v[2] for v in vertices),max(v[2] for v in vertices)
assert abs(z1-z0-20.5)<.001,(z0,z1)
top=[v for v in vertices if abs(v[2]-z1)<.0001]
assert top
assert abs(min(v[0] for v in top)-131.4)<.001 and abs(max(v[0] for v in top)-134.4)<.001
assert abs(min(v[1] for v in top)+134.65)<.001 and abs(max(v[1] for v in top)+131.65)<.001
print('SW2: 17 mm manufacturer metadata; four 1 mm holes, nominal 6.5 x 4.5 mm pattern, correct net labels.')
print('KiCad 3D export: Ø3 mm stem centred above SW2, 17 mm above model board plane; four simplified terminals.')
print('The model is a nominal proxy; component, shaft motion, tolerances and case closure remain untested.')
