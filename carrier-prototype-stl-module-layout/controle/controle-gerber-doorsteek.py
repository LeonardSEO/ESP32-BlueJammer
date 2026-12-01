#!/usr/bin/env python3
"""Compare these concept Gerbers and Excellon files with the KiCad board.

This is a targeted coordinate/count check, not a Gerber viewer or fab approval.
Run with KiCad's bundled Python after exporting the project with the documented
absolute-origin, metric, 4.6 Gerber and decimal Excellon settings.
"""
from collections import Counter, defaultdict
from pathlib import Path
import re
import wx
app = wx.App(False)
import pcbnew

root = Path(__file__).resolve().parents[1]
base = root / 'controle/gerber-doorsteek/carrier_doorsteek'
board = pcbnew.LoadBoard(str(root / 'carrier_doorsteek.kicad_pcb'))
mm = pcbnew.ToMM
pt = lambda p: (round(mm(p.x), 6), round(-mm(p.y), 6))

def drills(path):
    text = path.read_text()
    assert 'METRIC' in text and 'G90' in text, path
    tools = {int(n): float(d) for n, d in re.findall(r'^T(\d+)C([0-9.]+)$', text, re.M)}
    result = Counter()
    active = None
    for line in text.splitlines():
        tool = re.fullmatch(r'T(\d+)', line)
        coord = re.fullmatch(r'X(-?[0-9.]+)Y(-?[0-9.]+)', line)
        if tool:
            active = int(tool.group(1))
        elif coord:
            assert active in tools
            result[(round(float(coord.group(1)), 6), round(float(coord.group(2)), 6), tools[active])] += 1
    return result

expected = {'PTH': Counter(), 'NPTH': Counter()}
paste = {'F': Counter(), 'B': Counter()}
for footprint in board.GetFootprints():
    for pad in footprint.Pads():
        position = pt(pad.GetPosition())
        if pad.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH):
            drill = pad.GetDrillSize()
            assert drill.x == drill.y, 'This check currently supports round holes only.'
            key = 'PTH' if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH else 'NPTH'
            drill_position = tuple(round(v, 3) for v in position)
            expected[key][(*drill_position, round(mm(drill.x), 3))] += 1
        for side, layer in (('F', pcbnew.F_Paste), ('B', pcbnew.B_Paste)):
            if pad.GetLayerSet().Contains(layer):
                paste[side][position] += 1
for track in board.GetTracks():
    if isinstance(track, pcbnew.PCB_VIA):
        position = tuple(round(v, 3) for v in pt(track.GetPosition()))
        expected['PTH'][(*position, round(mm(track.GetDrillValue()), 3))] += 1
for kind in ('PTH', 'NPTH'):
    actual = drills(Path(str(base) + f'-{kind}.drl'))
    assert actual == expected[kind], (kind, expected[kind] - actual, actual - expected[kind])
    print(f'{kind}: {sum(actual.values())} drill coordinates and diameters match the board.')

def flashes(path):
    text = path.read_text()
    assert '%FSLAX46Y46*%' in text and '%MOMM*%' in text, path
    return Counter((int(x) / 1e6, int(y) / 1e6)
                   for x, y in re.findall(r'^X(-?\d+)Y(-?\d+)D03\*$', text, re.M))
for side, ext in (('F', 'gtp'), ('B', 'gbp')):
    actual = flashes(Path(str(base) + f'-{side}_Paste.{ext}'))
    assert actual == paste[side], (side, paste[side] - actual, actual - paste[side])
    print(f'{side}.Paste: {sum(actual.values())} flashes match the board SMD pad locations.')

edge = Path(str(base) + '-Edge_Cuts.gm1').read_text()
assert '%FSLAX46Y46*%' in edge and '%MOMM*%' in edge
current = None
segments = []
for x, y, op in re.findall(r'^X(-?\d+)Y(-?\d+)D(0[12])\*$', edge, re.M):
    point = (int(x) / 1e6, int(y) / 1e6)
    if op == '02':
        current = point
    else:
        assert current is not None
        segments.append((current, point))
        current = point
degree = defaultdict(int)
for a, b in segments:
    degree[a] += 1
    degree[b] += 1
assert len(segments) == 4 and len(degree) == 4 and all(v == 2 for v in degree.values())
xs, ys = zip(*degree)
assert round(max(xs)-min(xs), 6) == 48.3 and round(max(ys)-min(ys), 6) == 61.2
print('Edge.Cuts: one four-segment, closed 48.30 x 61.20 mm outline by centreline.')
# Compare every pad flash and its Gerber X2 net attribute on each copper side.
# This checks positions, connectivity labels and the socket-pad apertures, not
# trace/zone topology, thermal geometry or a manufacturer Gerber interpretation.
for side, layer, suffix in (('F',pcbnew.F_Cu,'gtl'),('B',pcbnew.B_Cu,'gbl')):
    expected_pads=Counter()
    for f in board.GetFootprints():
        for p in f.Pads():
            if p.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH or not p.GetLayerSet().Contains(layer):continue
            x,y=pt(p.GetPosition())
            expected_pads[(f.GetReference(),p.GetNumber(),x,y,p.GetNetname())]+=1
    source=Path(str(base)+f'-{side}_Cu.{suffix}').read_text()
    apertures={n:(kind,params) for n,kind,params in re.findall(r'%ADD(\d+)([A-Za-z0-9]+),([^*]+)\*%',source)}
    actual=Counter();current_pad=None;current_net='';current_aperture=None;socket_shapes=Counter()
    for line in source.splitlines():
        if line=='%TD*%':current_pad=None;current_net=''
        elif line.startswith('%TO.P,'):
            match=re.fullmatch(r'%TO\.P,([^,]+),([^*]+)\*%',line)
            if not match:raise SystemExit(f'Unexpected pad attribute: {line}')
            current_pad=(match[1],match[2])
        elif line.startswith('%TO.N,'):
            match=re.fullmatch(r'%TO\.N,([^*]+)\*%',line)
            if not match:raise SystemExit(f'Unexpected net attribute: {line}')
            current_net=match[1]
        else:
            sel=re.fullmatch(r'D(\d+)\*',line)
            if sel:current_aperture=sel[1]
            flash=re.fullmatch(r'X(-?\d+)Y(-?\d+)D03\*',line)
            if flash and current_pad:
                x,y=int(flash[1])/1e6,int(flash[2])/1e6
                ref,pin=current_pad
                actual[(ref,pin,x,y,current_net)]+=1
                if ref in ('J1','J2'):
                    assert current_aperture in apertures
                    kind,params=apertures[current_aperture]
                    dimensions=tuple(float(x) for x in params.split('X'))
                    if pin=='1':assert kind=='R' and dimensions==(1.7,1.7),(ref,pin,kind,dimensions)
                    else:assert kind=='C' and dimensions==(1.7,),(ref,pin,kind,dimensions)
                    socket_shapes[(ref,pin)]+=1
    assert actual==expected_pads,(side,expected_pads-actual,actual-expected_pads)
    assert len(socket_shapes)==38 and all(n==1 for n in socket_shapes.values())
    print(f'{side}.Cu: {sum(actual.values())} pad locations and X2 net labels match; 38 socket apertures are 1.70 mm.')
# Compare solder-mask flash centres for all pad openings, including NPTH holes.
for side,layer,suffix in (('F',pcbnew.F_Mask,'gts'),('B',pcbnew.B_Mask,'gbs')):
    expected_mask=Counter()
    for f in board.GetFootprints():
        for p in f.Pads():
            if p.GetLayerSet().Contains(layer):expected_mask[pt(p.GetPosition())]+=1
    actual_mask=flashes(Path(str(base)+f'-{side}_Mask.{suffix}'))
    assert actual_mask==expected_mask,(side,expected_mask-actual_mask,actual_mask-expected_mask)
    print(f'{side}.Mask: {sum(actual_mask.values())} pad-opening centres match.')
# Compare the exact SMD paste flash definitions with the copper and mask
# flashes at each paste centre. This is cross-layer equality only, not a
# stencil design rule, process allowance, or comparison to a datasheet.
def flash_apertures(path):
    source=path.read_text()
    assert '%FSLAX46Y46*%' in source and '%MOMM*%' in source
    shapes={n:(kind,params) for n,kind,params in re.findall(
        r'%ADD(\d+)([A-Za-z0-9]+),([^*]+)\*%',source)}
    macro=re.findall(r'%AMRoundRect\*(.*?)%',source,re.S)
    selected=None;result={}
    for line in source.splitlines():
        select=re.fullmatch(r'D(\d+)\*',line)
        if select:selected=select[1]
        flash=re.fullmatch(r'X(-?\d+)Y(-?\d+)D03\*',line)
        if flash:
            assert selected in shapes,(path,line)
            pos=(int(flash[1]),int(flash[2]))
            assert pos not in result,(path,pos)
            result[pos]=shapes[selected]
    return result,macro

for side,cu_ext,mask_ext,paste_ext in (('F','gtl','gts','gtp'),('B','gbl','gbs','gbp')):
    cu,cu_macro=flash_apertures(Path(str(base)+f'-{side}_Cu.{cu_ext}'))
    mask,mask_macro=flash_apertures(Path(str(base)+f'-{side}_Mask.{mask_ext}'))
    paste,paste_macro=flash_apertures(Path(str(base)+f'-{side}_Paste.{paste_ext}'))
    assert len(cu_macro)==len(mask_macro)==len(paste_macro)==1
    assert cu_macro==mask_macro==paste_macro
    for pos,shape in paste.items():
        assert cu.get(pos)==shape and mask.get(pos)==shape,(side,pos,shape,cu.get(pos),mask.get(pos))
    print(f'{side}.Paste: {len(paste)} aperture definitions equal copper and mask at the same centres.')
print('Stencil process allowances, actual copper clearances, viewer alignment and fabrication remain to review.')
