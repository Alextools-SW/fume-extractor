#!/usr/bin/env python3
"""Export and inspect prototype OpenSCAD parts with only Python stdlib."""
from pathlib import Path
import collections, json, os, re, struct, subprocess, sys
root=Path(__file__).resolve().parents[1]
out=root/'build'
out.mkdir(exist_ok=True)
budget='--budget' in sys.argv
parts=['inlet','prefilter_chamber','support_grid','carbon_chamber','hepa_chamber','hepa_retainer','outlet','fan_adapter','fit_coupon']

if budget:
    parts=['budget_inlet','budget_outlet','budget_guard']
    out=root/'build'/'budget'
    out.mkdir(exist_ok=True)

def triangles(path):
    b=path.read_bytes()
    if len(b)>=84 and len(b)==84+50*struct.unpack_from('<I',b,80)[0]:
        for off in range(84,len(b),50):
            vals=struct.unpack_from('<12fH',b,off)
            yield [tuple(round(x,4) for x in vals[i:i+3]) for i in (3,6,9)]
    else:
        vs=[tuple(round(float(x),4) for x in m) for m in re.findall(rb'vertex\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s+([-\d.eE+]+)',b)]
        assert len(vs)%3==0
        for j in range(0,len(vs),3): yield vs[j:j+3]

def verify(path):
    tt=list(triangles(path))
    assert tt, path
    xyz=[v for t in tt for v in t]
    dims=[round(max(p[i] for p in xyz)-min(p[i] for p in xyz),3) for i in range(3)]
    undirected=collections.Counter()
    directed=collections.Counter()
    for a,b,c in tt:
        assert len({a,b,c})==3, f'degenerate triangle {path}'
        for e in ((a,b),(b,c),(c,a)):
            directed[e]+=1
            undirected[tuple(sorted(e))]+=1
    bad=sum(1 for (a,b),n in undirected.items() if n!=2 or directed[a,b]!=1 or directed[b,a]!=1)
    assert bad==0, f'{path.name}: {bad} nonmanifold/inconsistent edges'
    assert all(x<=256.01 for x in dims), (path,dims)
    return {'part':path.stem,'dimensions_mm':dims,'triangles':len(tt),'closed_oriented_edges':True}

results=[]
for p in parts:
    f=out/f'{p}.stl'
    proc=subprocess.run(['openscad','-o',str(f),'-D',f'part="{p}"',str(root/'mechanics/enclosure.scad')],capture_output=True,text=True)
    if proc.returncode or 'ERROR:' in proc.stderr or not f.exists():
        raise RuntimeError(proc.stderr)
    results.append(verify(f))
    print(results[-1],flush=True)
(out/'cad-validation.json').write_text(json.dumps(results,indent=2)+'\n')
