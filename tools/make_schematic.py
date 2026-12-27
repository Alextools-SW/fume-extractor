#!/usr/bin/env python3
"""Regenerate initial harness schematic, using installed KiCad symbol definitions."""
from pathlib import Path
import uuid, json
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'electronics/power.kicad_sch'
LIB=Path('/usr/share/kicad/symbols')
def uid(label):return str(uuid.uuid5(uuid.NAMESPACE_URL,'FumeExtractor-R01/'+label))
def q(v):return json.dumps(v)
def sym_text(lib,name):
    s=(LIB/(lib+'.kicad_sym')).read_text(); i=s.index('(symbol "'+name+'"')
    level=0;quote=False;esc=False
    for j in range(i,len(s)):
        c=s[j]
        if quote:
            if esc:esc=False
            elif c=='\\':esc=True
            elif c=='"':quote=False
        elif c=='"':quote=True
        elif c=='(':level+=1
        elif c==')':
            level-=1
            if level==0:break
    return s[i:j+1].replace('(symbol "'+name+'"','(symbol "'+lib+':'+name+'"',1)
def prop(n,v,x,y,hidden=False):
    return f'(property {q(n)} {q(v)} (at {x} {y} 0) (effects (font (size 1.27 1.27)) {"(hide yes)" if hidden else ""}))'
root_id=uid('root')
def inst(lib,ref,value,x,y,orientation,pins,mirror='',ref_y=None,val_y=None):
    if ref_y is None:ref_y=y-8.89
    if val_y is None:val_y=y-5.08
    return f'''(symbol (lib_id {q(lib)}) (at {x} {y} {orientation}) {mirror} (unit 1)
      (in_bom yes) (on_board yes) (dnp no) (uuid "{uid(ref)}")
      {prop("Reference",ref,x,ref_y)} {prop("Value",value,x,val_y)}
      {prop("Footprint","",x,y,True)} {prop("Datasheet","",x,y,True)} {prop("Description","",x,y,True)}
      {''.join(f'(pin "{pin}" (uuid "{uid(ref+"-"+str(pin))}"))' for pin in pins)}
      (instances (project "power" (path "/{root_id}" (reference "{ref}") (unit 1))))
    )'''
def wire(a,b):
    return f'(wire (pts (xy {a[0]} {a[1]}) (xy {b[0]} {b[1]})) (stroke (width 0) (type default)) (uuid "{uid(str(a)+str(b))}"))'
def label(t,x,y):
    return f'(label {q(t)} (at {x} {y} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid(t)}"))'
def note(t,x,y,sz=1.5):
    return f'(text {q(t)} (at {x} {y} 0) (effects (font (size {sz} {sz})) (justify left)) (uuid "{uid(t)}"))'
insts=[
 inst('Connector_Generic:Conn_01x02','J1','24 V INPUT',60.96,76.2,0,[1,2],mirror='(mirror y)'),
 inst('Device:Fuse','F1','2 A T (provisional)',88.9,76.2,90,[1,2]),
 inst('Switch:SW_SPST','SW1','>=3 A / 30 VDC',121.92,76.2,0,[1,2]),
 inst('Connector_Generic:Conn_01x03','J2','AF00 BLOWER',177.8,78.74,0,[1,2,3],ref_y=67.31,val_y=71.12),
]
# J1 mirror Y flips x; J2 pins centered at y 76.2,78.74,81.28.
paths=[
 ((66.04,76.2),(85.09,76.2)),
 ((92.71,76.2),(116.84,76.2)),
 ((127.0,76.2),(172.72,76.2)),
 ((66.04,78.74),(72.39,78.74)),
 ((72.39,78.74),(72.39,91.44)),
 ((72.39,91.44),(165.1,91.44)),
 ((165.1,91.44),(165.1,78.74)),
 ((165.1,78.74),(172.72,78.74)),
]
content=['(kicad_sch (version 20250114) (generator eeschema) (generator_version "10.0")',
f'(uuid "{root_id}") (paper "A4")',
'(title_block (title "Fume Extractor R0.1 - low voltage wiring") (date "2026-12-27") (rev "0.1"))',
'(lib_symbols '+''.join(sym_text(l,n) for l,n in [('Connector_Generic','Conn_01x02'),('Connector_Generic','Conn_01x03'),('Device','Fuse'),('Switch','SW_SPST')])+')',
*insts,*[wire(*p) for p in paths],
label('24V_IN',73.66,76.2),label('24V_FUSED',96.52,76.2),label('24V_SWITCHED',135.89,76.2),label('0V_RETURN',101.6,91.44),
f'(no_connect (at 172.72 81.28) (uuid "{uid("tach-nc")}"))',
note('External certified Mean Well GST60A24-P1J, 24 V DC / 2.5 A; NO INTERNAL MAINS.',48.26,52.07),
note('J2 pin 3: tach, insulate and leave unconnected.',173.99,85.09,1.27),
note('Check polarity, exact blower wire assignment, DC ratings and inrush before connection.',48.26,104.14),
note('Fuse sizing provisional. Guard fan and protect cables; no unverified PWM.',48.26,111.76),
note('Prototype only - not a certified protective device.',48.26,119.38),
'(sheet_instances (path "/" (page "1"))) (embedded_fonts no) )']
OUT.write_text('\n'.join(content)+'\n')
