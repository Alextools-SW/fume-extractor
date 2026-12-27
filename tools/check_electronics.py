#!/usr/bin/env python3
"""Check harness connectivity and ERC using KiCad CLI."""
from pathlib import Path
import subprocess,re
root=Path(__file__).resolve().parents[1]
out=root/'build'
out.mkdir(exist_ok=True)
sch=root/'electronics/power.kicad_sch'
subprocess.run(['kicad-cli','sch','export','netlist',str(sch),'-o',str(out/'power.net')],check=True)
net=(out/'power.net').read_text()
nets={}
for item in re.split(r'\(net\s*\(code',net)[1:]:
    name=re.search(r'\(name "([^"]+)"\)',item).group(1)
    nets[name]={p for p in re.findall(r'\(ref "([^"]+)"\)\s*\(pin "([^"]+)"\)',item)}
expected={'/24V_IN':{('J1','1'),('F1','1')},'/24V_FUSED':{('F1','2'),('SW1','1')},'/24V_SWITCHED':{('SW1','2'),('J2','1')},'/0V_RETURN':{('J1','2'),('J2','2')}}
for n,p in expected.items():assert nets.get(n)==p,(n,nets.get(n))
for n,p in nets.items():
    if ('J2','3') in p: assert p=={('J2','3')},(n,p)
subprocess.run(['kicad-cli','sch','erc',str(sch),'-o',str(out/'power.rpt')],check=True)
rpt=(out/'power.rpt').read_text()
assert re.search(r'Errors 0',rpt),rpt
print('Harness nets verified: input/fused/switched/return; tach unconnected; zero ERC errors.')
