#!/usr/bin/env python3
"""Check the alternate SLW carrier against the reference and 3D envelopes.

Run with KiCad's bundled Python. This does not identify a real ESP32 board,
confirm its mating pins, or prove fit of a complete closed assembly.
"""
from pathlib import Path
import argparse
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--cli', default=shutil.which('kicad-cli') or
                    '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli')
args = parser.parse_args()
reference = pcbnew.LoadBoard(str(root/'carrier_prototype.kicad_pcb'))
alternate = pcbnew.LoadBoard(str(root/'carrier_lage_socket.kicad_pcb'))
old = {f.GetReference(): f for f in reference.GetFootprints()}
new = {f.GetReference(): f for f in alternate.GetFootprints()}
assert old.keys() == new.keys()
# All objects outside the two connector footprints remain byte-for-byte unchanged.
board_a=(root/'carrier_prototype.kicad_pcb').read_text()
board_b=(root/'carrier_lage_socket.kicad_pcb').read_text()
pat_a=r'(?ms)^\t\(footprint "CarrierLocal:DevKit_PinSocket_1x19"\n.*?^\t\)'
pat_b=r'(?ms)^\t\(footprint "CarrierLocal:DevKit_Low_1x19"\n.*?^\t\)'
clean_a,count_a=re.subn(pat_a,'[socket footprint]',board_a)
clean_b,count_b=re.subn(pat_b,'[socket footprint]',board_b)
assert count_a==count_b==2 and clean_a==clean_b
sch_a=(root/'carrier_prototype.kicad_sch').read_text()
sch_b=(root/'carrier_lage_socket.kicad_sch').read_text()
for a,b in [('DevKit_Low_1x19','DevKit_PinSocket_1x19'),('SLW-119-01-L-S','SSW-119-01-G-S'),
            ('https://suddendocs.samtec.com/catalog_english/slw.pdf','https://suddendocs.samtec.com/catalog_english/ssw_th.pdf')]:
    assert sch_b.count(a)==2
    sch_b=sch_b.replace(a,b)
assert sch_a==sch_b
lib = pcbnew.FootprintLoad(str(root/'CarrierLocal.pretty'),'DevKit_Low_1x19')
assert lib is not None
assert {p.GetNumber() for p in lib.Pads()} == {str(n) for n in range(1,20)}
lib_lines=[x for x in lib.GraphicalItems() if isinstance(x,pcbnew.PCB_SHAPE) and x.GetLayer()==pcbnew.F_Fab]
lib_pts=[(round(pcbnew.ToMM(q.x),3),round(pcbnew.ToMM(q.y),3)) for x in lib_lines for q in (x.GetStart(),x.GetEnd())]
assert len(lib_lines)==5 and (min(q[0] for q in lib_pts),max(q[0] for q in lib_pts),
                            min(q[1] for q in lib_pts),max(q[1] for q in lib_pts))==(-1.27,1.27,-1.27,46.99)
for p in lib.Pads():
    assert round(pcbnew.ToMM(p.GetDrillSize().x),3) == .86
    assert round(pcbnew.ToMM(p.GetSize().x),3) == 1.7
netlist = ET.parse(root/'controle/netlijst-lage-socket.xml')
components = {c.get('ref'): c for c in netlist.findall('./components/comp')}
for ref in ('J1','J2'):
    a,b=old[ref],new[ref]
    assert b.GetFPID().GetLibNickname() == 'CarrierLocal'
    assert b.GetFPID().GetLibItemName() == 'DevKit_Low_1x19'
    assert b.GetFieldText('MPN') == 'SLW-119-01-L-S'
    assert b.GetFieldText('BOM_Choice') == 'PROVISIONAL'
    fields={x.get('name'):x.text for x in components[ref].findall('./fields/field')}
    assert fields['MPN'] == b.GetFieldText('MPN')
    aa={p.GetNumber():p for p in a.Pads()};bb={p.GetNumber():p for p in b.Pads()}
    assert aa.keys()==bb.keys()=={str(n) for n in range(1,20)}
    for number,p in bb.items():
        q=aa[number]
        assert p.GetPosition()==q.GetPosition() and p.GetNetname()==q.GetNetname()
        assert p.GetSize()==q.GetSize()
        assert round(pcbnew.ToMM(p.GetDrillSize().x),3)==.86
    lines=[x for x in b.GraphicalItems() if isinstance(x,pcbnew.PCB_SHAPE) and x.GetLayer()==pcbnew.F_Fab]
    pts=[(round(pcbnew.ToMM(q.x),3),round(pcbnew.ToMM(q.y),3)) for x in lines for q in (x.GetStart(),x.GetEnd())]
    y=102.1 if ref=='J1' else 127.5
    assert len(lines)==5 and (min(q[0] for q in pts),max(q[0] for q in pts),
                            min(q[1] for q in pts),max(q[1] for q in pts))==(
                                100.87,149.13,round(y-1.27,3),round(y+1.27,3))
model='${KIPRJMOD}/CarrierLocal.3dshapes/SLW_119_nominaal_envelop.step'
assert (root/'carrier_lage_socket.kicad_pcb').read_text().count(model)==2
assert (root/'CarrierLocal.pretty/DevKit_Low_1x19.kicad_mod').read_text().count(model)==1
with tempfile.TemporaryDirectory(prefix='slw-3d-check-') as tmp:
    out=Path(tmp)/'sockets.stl'
    run=subprocess.run([args.cli,'pcb','export','stl','--no-board-body','--component-filter','J1,J2',
                        '-o',str(out),str(root/'carrier_lage_socket.kicad_pcb')],capture_output=True,text=True)
    if run.returncode or not out.is_file():raise SystemExit(run.stdout+run.stderr)
    vertices=[tuple(map(float,x)) for x in re.findall(
        r'(?m)^\s*vertex\s+([-+\d.eE]+)\s+([-+\d.eE]+)\s+([-+\d.eE]+)',out.read_text())]
assert len(vertices)==480*3
levels=sorted({round(z,4) for _,_,z in vertices})
assert len(levels)==3 and abs((levels[1]-levels[0])-2.92)<.001 and abs((levels[2]-levels[1])-4.57)<.001
bottom={(round(x,4),round(y,4)) for x,y,z in vertices if abs(z-levels[0])<.0001}
top={(round(x,4),round(y,4)) for x,y,z in vertices if abs(z-levels[2])<.0001}
expected_bottom=set();expected_top=set()
for ref in ('J1','J2'):
    f=new[ref];pads=list(f.Pads());xs=[pcbnew.ToMM(p.GetPosition().x) for p in pads]
    y=-pcbnew.ToMM(f.GetPosition().y)
    for p in pads:
        pos=p.GetPosition();x,yy=pcbnew.ToMM(pos.x),-pcbnew.ToMM(pos.y)
        expected_bottom.update((round(x+dx,4),round(yy+dy,4)) for dx in (-.32,.32) for dy in (-.32,.32))
    expected_top.update((round(x,4),round(yy,4)) for x in (min(xs)-1.27,max(xs)+1.27) for yy in (y-1.27,y+1.27))
assert bottom==expected_bottom and top==expected_top
print('38 alternate PTH holes: 0.86 mm; pad centres, copper sizes and net names match the current carrier.')
print('Outside the two socket footprints, the PCB is unchanged; schematic differs only in the socket choice.')
print('Two SLW nominal bodies 48.26 x 2.54 x 4.57 mm and 38 tail envelopes align with their pads.')
print('Model is a solid proxy; actual mating pins, USB-C board and complete fit remain unverified.')
