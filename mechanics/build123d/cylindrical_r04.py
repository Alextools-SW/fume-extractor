"""Experimental R0.4 cylindrical cartridge module. Not validated for exposure control.

Dimensions in mm; build123d 0.10.0. Reference geometry only until the actual
cartridge, hose, seal lands and blower interfaces are measured. No fan impeller.
"""
from pathlib import Path
import argparse
import json
import collections
import re
import struct
from itertools import combinations
from math import cos, sin, tau, pi
from build123d import (
    Align, Axis, Circle, Color, Compound, Cylinder, LinearJoint, Location,
    Plane, Pos, RigidJoint, Rot, export_gltf, export_step, export_stl, loft,
)

# Published cartridge dimensions (vhbw DH-JH01/DH-JH06 compatible).
FILTER_OD, FILTER_ID, FILTER_H = 131, 85, 93
# Assumptions: measured end faces must support these compression seals.
SEAL_OD, SEAL_ID, SEAL_COMPRESSED = 129, 87, 2
LOCATOR_ID, LOCATOR_OD, LOCATOR_H = FILTER_OD + 2, FILTER_OD + 7, 4
FLOOR = 5
FILTER_Z = FLOOR + SEAL_COMPRESSED
FILTER_TOP = FILTER_Z + FILTER_H
CAP_Z = FILTER_TOP + SEAL_COMPRESSED
FLANGE_SEAL_COMPRESSED = 2
BODY_H = CAP_Z - FLANGE_SEAL_COMPRESSED
BODY_OD, BODY_ID = 160, 153  # nominal air annulus 11 mm radially
FLANGE_OD, FLANGE_H, BOLT_PCD = 184, 6, 170
BOLT_COUNT, BOLT_CLR = 6, 4.5
FLANGE_SEAL_OD, FLANGE_SEAL_ID = 163, 153
PORT_OD, PORT_ID = 63, 56
PORT_Z, PORT_END = 50, 110
CAP_THICKNESS, TRANSITION_H, COLLAR_H = 5, 23, 20
ALIGN = (Align.CENTER, Align.CENTER, Align.MIN)

def cyl(d, height, z=0):
    return Pos(0, 0, z) * Cylinder(d / 2, height, align=ALIGN)

def ring(od, id_, height, z=0):
    return cyl(od, height, z) - cyl(id_, height + 2, z - 1)

def x_cyl(d, length, x, z):
    return Pos(x, 0, z) * Rot(0, 90, 0) * cyl(d, length)

def named(part, label, colour):
    part.label, part.color = label, Color(colour)
    return part

def bolt_holes(part, depth, z):
    for i in range(BOLT_COUNT):
        a = tau * i / BOLT_COUNT + pi / 6
        part -= Pos(BOLT_PCD/2*cos(a), BOLT_PCD/2*sin(a), 0) * cyl(BOLT_CLR, depth+2, z-1)
    return part

def chamber():
    # Closed bottom: no bypass through lower core. Side inlet opens into the
    # dirty-side annulus, not the clean core. Nominal 63 mm hose spigot.
    p = cyl(BODY_OD, BODY_H) + cyl(FLANGE_OD, FLANGE_H, BODY_H-FLANGE_H)
    p -= cyl(BODY_ID, BODY_H-FLOOR+1, FLOOR)
    p += x_cyl(PORT_OD, PORT_END-72, 72, PORT_Z)
    p -= x_cyl(PORT_ID, PORT_END+1, 0, PORT_Z)
    # Clear internal intrusion from the added boss; do not remove floor.
    p -= cyl(BODY_ID, BODY_H-FLOOR+1, FLOOR)
    p += ring(LOCATOR_OD,LOCATOR_ID,LOCATOR_H+.1,FLOOR-.1)
    return named(bolt_holes(p, FLANGE_H, BODY_H-FLANGE_H),'dirty_chamber','steelblue')

def conical(da, db, z0, z1):
    return loft([Plane.XY.offset(z0)*Circle(da/2), Plane.XY.offset(z1)*Circle(db/2)], ruled=True)

def cap():
    # Replaceable clean-side cap: use standard hose to a separately mounted
    # centrifugal blower for flow testing, then design a direct blower adapter.
    # No undocumented fan bolt pattern or inlet offset is assumed.
    z1=CAP_THICKNESS
    z2=z1+TRANSITION_H
    p=cyl(FLANGE_OD,z1)
    p+=ring(LOCATOR_OD,LOCATOR_ID,LOCATOR_H+.1,-LOCATOR_H)
    p+=conical(94, PORT_OD, z1-.1, z2)
    p+=cyl(PORT_OD,COLLAR_H,z2-.1)
    p-=cyl(FILTER_ID,z1+2,-1)
    p-=conical(FILTER_ID,PORT_ID,z1-.1,z2+.1)
    p-=cyl(PORT_ID,COLLAR_H+2,z2-.1)
    return named(bolt_holes(p,z1,0),'clean_cap_63mm','slategray')

def cartridge():
    # Simplified annular envelope, not filter media geometry. Axial opening
    # deliberately modelled at both ends; bottom seal closes the lower end.
    return named(ring(FILTER_OD,FILTER_ID,FILTER_H,FILTER_Z),'vhbw_filter_reference','ivory')

def gasket(od,id_,height,z,label):
    return named(ring(od,id_,height,z),label,'darkgray')

def assemble(exploded=False):
    base=chamber()
    lid=cap()
    # Removal joint after six bolts are removed; no live slide mechanism.
    slide=LinearJoint('service_axis',base,Axis((0,0,CAP_Z),(0,0,1)),(0,200))
    mate=RigidJoint('cap_mate',lid,Location())
    slide.connect_to(mate,position=175 if exploded else 0)
    assert abs(lid.bounding_box().min.Z-(CAP_Z-LOCATOR_H+(175 if exploded else 0)))<1e-5
    filter_ref=cartridge()
    lower=gasket(SEAL_OD,SEAL_ID,SEAL_COMPRESSED,FLOOR,'lower_core_seal_reference')
    upper=gasket(SEAL_OD,SEAL_ID,SEAL_COMPRESSED,FILTER_TOP,'upper_core_seal_reference')
    housing=gasket(FLANGE_SEAL_OD,FLANGE_SEAL_ID,FLANGE_SEAL_COMPRESSED,BODY_H,'housing_seal_reference')
    if exploded:
        lower=Pos(0,0,18)*lower
        filter_ref=Pos(0,0,55)*filter_ref
        upper=Pos(0,0,82)*upper
        housing=Pos(0,0,145)*housing
    return Compound(label='r04_exploded' if exploded else 'r04_assembled',
                    children=[base,lower,filter_ref,upper,housing,lid])

def verify_stl(path):
    """Check quantized oriented edge topology of exported STL."""
    b=path.read_bytes()
    if len(b)>=84 and len(b)==84+50*struct.unpack_from('<I',b,80)[0]:
        ts=[[tuple(round(x,4) for x in struct.unpack_from('<12fH',b,off)[i:i+3])
             for i in (3,6,9)] for off in range(84,len(b),50)]
    else:
        vs=[tuple(round(float(x),4) for x in m) for m in
            re.findall(rb'vertex\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s+([-\d.eE+]+)',b)]
        assert len(vs)%3==0
        ts=[vs[j:j+3] for j in range(0,len(vs),3)]
    edges=collections.Counter()
    directed=collections.Counter()
    for a,b,c in ts:
        assert len({a,b,c})==3
        for e in ((a,b),(b,c),(c,a)):
            edges[tuple(sorted(e))]+=1
            directed[e]+=1
    bad=sum(n!=2 or directed[a,b]!=1 or directed[b,a]!=1 for (a,b),n in edges.items())
    assert ts and bad==0,(path,len(ts),bad)
    return {'stl_triangles':len(ts),'stl_closed_oriented_edges':True}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path('build/cylindrical-r04'))
    out=parser.parse_args().output
    out.mkdir(parents=True,exist_ok=True)
    results={'status':'geometry only; no physical, airflow, leakage, heat or protection validation',
             'fit_assumptions_mm':{'cartridge_od':FILTER_OD,'cartridge_id':FILTER_ID,'cartridge_h':FILTER_H,
                                   'seal_od':SEAL_OD,'seal_id':SEAL_ID,'compressed_seal':SEAL_COMPRESSED},
             'print_parts':[], 'assemblies':[]}
    for p in (chamber(),cap()):
        assert p.is_valid and len(p.solids())==1,p.label
        s=p.bounding_box().size
        assert max(s.X,s.Y,s.Z)<250,(p.label,s)
        results['print_parts'].append({'part':p.label,'bbox_mm':[round(v,3) for v in (s.X,s.Y,s.Z)],'valid_single_solid':True})
        assert export_step(p,out/(p.label+'.step'))
        assert export_stl(p,out/(p.label+'.stl'),tolerance=.08,angular_tolerance=.15)
        results['print_parts'][-1].update(verify_stl(out/(p.label+'.stl')))
    for exploded in (False,True):
        model=assemble(exploded)
        assert all(child.is_valid for child in model.children)
        overlaps=[]
        for a,b in combinations(model.children,2):
            intersection=a & b
            volume=sum(s.volume for s in intersection.solids()) if intersection else 0
            if volume>0.01:
                overlaps.append([a.label,b.label,round(volume,4)])
        assert not overlaps,overlaps
        s=model.bounding_box().size
        stem='exploded' if exploded else 'assembled'
        assert export_step(model,out/(stem+'.step'))
        assert export_gltf(model,out/(stem+'.glb'),binary=True,linear_deflection=.15)
        results['assemblies'].append({'name':stem,'parts':len(model.children),'bbox_mm':[round(v,3) for v in (s.X,s.Y,s.Z)],'positive_volume_intersections':overlaps})
    (out/'validation.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))

if __name__=='__main__':
    main()
