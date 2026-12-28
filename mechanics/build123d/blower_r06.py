"""Experimental interchangeable blower interfaces, build123d 0.10.0.
Dimensions from Delta drawings; gasket lands and outlet lip fit not verified.
No rotating geometry. Do not run without securely supported ducts and guards.
"""
from pathlib import Path
from dataclasses import dataclass, asdict
import argparse, json, math
from build123d import Align, Box, Circle, Rectangle, Plane, Pos, Rot, Compound, loft, export_step, export_stl, export_gltf
from cylindrical_r04 import cyl, ring, conical, named, verify_stl

ALIGN=(Align.CENTER,Align.CENTER,Align.MIN)
PORT_OD=63
PORT_ID=56

@dataclass(frozen=True)
class Fan:
    sku:str
    box:tuple
    intake:float
    mounts:tuple
    outlet_outer:tuple
    outlet_inner_width:float
    seal_outer:float
    volts:int

FANS={
 'delta12':Fan('BFB1012VH-AF00',(97.2,94.4,33),58.9,((39,39),(-32,-32)),(33,57.9),29.3,76,12),
 'delta24':Fan('BFB1224GH-AF00',(120,120,32),76,((52.5,57.5),(-52.5,-47.5)),(32,60),26.7,94,24),
}

def inlet_plate(f):
    # Face positive Z points away from fan. 1mm bore clearance at intake;
    # broad annular face for measured gasket. Two diagonally opposite holes.
    bore=f.intake+1.0
    face=f.seal_outer+6
    p=cyl(face,6)
    for x,y in f.mounts:
        length=math.hypot(x,y)
        p+=Pos(x/2,y/2,0)*Rot(0,0,math.degrees(math.atan2(y,x)))*Box(length,16,6,align=ALIGN)
        p+=Pos(x,y,0)*cyl(17,6)
    p+=conical(face,PORT_OD,5.9,35)
    p+=cyl(PORT_OD,25,34.9)
    p-=cyl(bore,7,-1)
    p-=conical(bore,PORT_ID,5.9,35.1)
    p-=cyl(PORT_ID,27,34.9)
    for x,y in f.mounts:
        p-=Pos(x,y,0)*cyl(4.8,8,-1)
    return named(p,'inlet_adapter','orange')

def mounting_coupon(f):
    # Low material direct bolt/bore fit check; same face and holes as adapter.
    q=inlet_plate(f)&Box(200,200,6,align=ALIGN)
    return named(q,'inlet_fit_coupon','gold')

def outlet_socket(f):
    # Socket engages only nominal 4 mm of outlet. Clearance +0.8 each dimension.
    # Actual accessible insertion depth / lip / gasket must be measured.
    # Not a self-retaining connection. Independent duct support mandatory.
    w,h=f.outlet_outer
    inner=(w+.8,h+.8)
    outer=(w+8,h+8)
    p=loft([Plane.XY.offset(0)*Rectangle(*outer),
            Plane.XY.offset(7)*Rectangle(*outer),
            Plane.XY.offset(50)*Circle(PORT_OD/2),
            Plane.XY.offset(75)*Circle(PORT_OD/2)],ruled=True)
    passage=(f.outlet_inner_width+0.8,h-1)
    cavity=loft([Plane.XY.offset(-1)*Rectangle(*passage),
                 Plane.XY.offset(7)*Rectangle(*passage),
                 Plane.XY.offset(50)*Circle(PORT_ID/2),
                 Plane.XY.offset(76)*Circle(PORT_ID/2)],ruled=True)
    p-=cavity
    p-=Pos(0,0,-1)*Box(*inner,5,align=ALIGN)
    return named(p,'outlet_adapter','orange')

def outlet_coupon(f):
    return named(outlet_socket(f)&Box(100,100,7,align=ALIGN),'outlet_fit_coupon','gold')

def mounting_foot():
    # 2 identical standoffs, M4 through-bolt (washer/nut), rear nut pocket.
    # Base screws separate from fan attachment. No obstruction around central inlet.
    p=Box(42,24,5,align=ALIGN)+cyl(18,20)
    p-=cyl(4.6,22,-1)
    p-=cyl(10,6,-1) # round tool recess; retain with washer/nut before mounting
    for x in (-15,15):
        p-=Pos(x,0,0)*cyl(4.5,7,-1)
    return named(p,'mounting_foot','slategray')

def pressure_spool():
    # Inline 63 mm OD, 56 mm ID; one flush static tap with M5 pilot.
    # Tap M5 manually in printed boss; use sealed low-pressure fitting,
    # optional, verify no protrusion into bore. Not pressure-rated.
    p=cyl(63,80)+cyl(76,20,30)
    p-=cyl(56,82,-1)
    p-=Pos(27,0,40)*Rot(0,90,0)*cyl(2.5,13)
    p-=Pos(32,0,40)*Rot(0,90,0)*cyl(4.2,8)
    return named(p,'pressure_tap_spool','steelblue')

def export_part(part,out):
    assert part.is_valid and len(part.solids())==1,part.label
    bb=part.bounding_box().size
    assert max(bb)<=250
    if part.label in ('inlet_adapter','outlet_adapter','pressure_tap_spool'):
        assert sum(s.volume for s in (part & cyl(10,100,-1)).solids())<.01, (part.label,'blocked central passage')
    assert export_step(part,out/(part.label+'.step'))
    assert export_stl(part,out/(part.label+'.stl'),tolerance=.08,angular_tolerance=.15)
    return dict(name=part.label,bbox_mm=[round(v,3) for v in bb],single_valid_solid=True,**verify_stl(out/(part.label+'.stl')))

def display_assembly(f):
    # Separated parts layout for inspection, not a fully mated fan model.
    return Compound(label='blower_interface_kit',children=[
        inlet_plate(f),Pos(145,0,0)*outlet_socket(f),
        Pos(-75,-70,0)*mounting_foot(),Pos(-75,-105,0)*mounting_foot(),
        Pos(65,-100,0)*pressure_spool()])

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path('build/blower-r06'))
    args=parser.parse_args()
    for profile,f in FANS.items():
        out=args.output/profile
        out.mkdir(parents=True,exist_ok=True)
        parts=[inlet_plate(f),outlet_socket(f),mounting_coupon(f),outlet_coupon(f),mounting_foot(),pressure_spool()]
        report={'fan':asdict(f),'parts':[export_part(p,out) for p in parts],
                'actual_hardware_tested':False,'airflow_tested':False}
        a=display_assembly(f)
        assert export_gltf(a,out/'kit.glb',binary=True,linear_deflection=.16)
        assert export_step(a,out/'kit.step')
        (out/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
        print(profile,report,flush=True)
if __name__=='__main__':main()
