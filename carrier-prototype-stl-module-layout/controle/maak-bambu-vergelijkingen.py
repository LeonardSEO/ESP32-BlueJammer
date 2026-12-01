#!/usr/bin/env python3
"""Make temporary, non-printable-test controls from an enabled test 3MF.

These controls are only for comparing slicer geometry; they deliberately have
incomplete machine G-code inherited from the test copy and MUST NOT be sent to a printer.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.etree import ElementTree as ET
import argparse

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('source',type=Path)
ap.add_argument('directory',type=Path)
args=ap.parse_args()
source=args.source.resolve();folder=args.directory.resolve()
assert str(source).startswith('/private/tmp/') and str(folder).startswith('/private/tmp/'), 'Use /tmp for controls.'
assert folder.is_dir()
ns={'c':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
ET.register_namespace('',ns['c'])
for mode in ('no-cut','no-support','no-oled'):
    target=folder/f'case-{mode}-control.3mf'
    assert not target.exists(),target
    with ZipFile(source) as z,ZipFile(target,'w',ZIP_DEFLATED) as w:
        config=ET.fromstring(z.read('Metadata/model_settings.config'))
        selected=set()
        for obj in config.findall('object'):
            for part in list(obj.findall('part')):
                name=next((x.get('value') for x in part.findall('metadata') if x.get('key')=='name'),'')
                take = ((part.get('subtype') == 'negative_part') if mode == 'no-cut'
                        else name.startswith(('Printsteun','Centreerpen')) if mode == 'no-support'
                        else name.startswith(('OLED-steun','OLED-pen')))
                if take:selected.add(part.get('id'));obj.remove(part)
        assert len(selected)==(7 if mode=='no-cut' else 8),(mode,selected)
        for name in z.namelist():
            data=z.read(name)
            if name=='Metadata/model_settings.config':data=ET.tostring(config,encoding='utf-8',xml_declaration=True)
            if name=='3D/3dmodel.model':
                model=ET.fromstring(data)
                for components in model.findall('.//c:components',ns):
                    for component in list(components):
                        if component.get('objectid') in selected:components.remove(component)
                data=ET.tostring(model,encoding='utf-8',xml_declaration=True)
            w.writestr(name,data)
    with ZipFile(target) as z:assert z.testzip() is None
    print(mode,target,'removed',len(selected),'components')
