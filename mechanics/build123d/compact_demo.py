"""R0.3 CAD workflow pilot, NOT a validated or fabrication-ready extractor.

Target envelope based on the published Kärcher VC2 2.863-237.0 dimensions.
Seal land, tabs, filter direction, gas treatment and actual operating flow unknown.
Units mm. Build with Python 3.12 and build123d 0.10.0.
"""
from pathlib import Path
import argparse
import json
from build123d import (
    Align, Axis, Box, Circle, Color, Compound, Cylinder, LinearJoint, Location,
    Plane, Pos, Rectangle, RigidJoint, Rot, export_gltf, export_step, export_stl, loft,
)

FILTER_X, FILTER_Y, FILTER_Z = 156, 109, 25
FIT_X, FIT_Y = FILTER_X + 1.5, FILTER_Y + 1.5
FLANGE_X, FLANGE_Y = 176, 140
BODY_X, BODY_Y = 166, 120
HOLDER_Z = 35
SEAT_Z = 4
SEAT_X, SEAT_Y = 148, 101  # placeholder pending real seal-land measurement
FLANGE_Z = 4
FAN_PITCH = 105
FAN_HOLE = 114
FAN_FRAME = 120
FAN_DEPTH = 38  # reference server fan, interchangeable with 25 mm fan
TRANSITION_Z = 46
MOUTH_X, MOUTH_Y = 110, 70
ALIGN = (Align.CENTER, Align.CENTER, Align.MIN)

def box(x, y, z, at=0):
    return Pos(0, 0, at) * Box(x, y, z, align=ALIGN)

def cyl(diameter, z, at=0):
    return Pos(0, 0, at) * Cylinder(diameter / 2, z, align=ALIGN)

def rect_loft(a, b, z0, z1):
    return loft([Plane.XY.offset(z0) * Rectangle(*a), Plane.XY.offset(z1) * Rectangle(*b)], ruled=True)

def flange_holes(part, depth, at=0):
    for x in (-83, 83):
        for y in (-64, 64):
            part -= Pos(x, y, 0) * cyl(4.5, depth + 2, at - 1)
    return part

def fan_holes(part, depth, at=0):
    for x in (-FAN_PITCH / 2, FAN_PITCH / 2):
        for y in (-FAN_PITCH / 2, FAN_PITCH / 2):
            part -= Pos(x, y, 0) * cyl(4.5, depth + 2, at - 1)
    return part

def named(part, label, color):
    part.label, part.color = label, Color(color)
    return part

def holder():
    result = box(BODY_X, BODY_Y, HOLDER_Z)
    result += box(FLANGE_X, FLANGE_Y, FLANGE_Z)
    result += box(FLANGE_X, FLANGE_Y, FLANGE_Z, HOLDER_Z - FLANGE_Z)
    result -= box(FIT_X, FIT_Y, HOLDER_Z - SEAT_Z + 1, SEAT_Z)
    result -= box(SEAT_X, SEAT_Y, SEAT_Z + 2, -1)
    return named(flange_holes(result, HOLDER_Z), 'filter_holder', 'steelblue')

def inlet():
    result = box(FLANGE_X, FLANGE_Y, FLANGE_Z)
    result += rect_loft((BODY_X, BODY_Y), (MOUTH_X+8, MOUTH_Y+8), FLANGE_Z-.1, TRANSITION_Z)
    result -= rect_loft((SEAT_X, SEAT_Y), (MOUTH_X, MOUTH_Y), -1, TRANSITION_Z+1)
    return named(flange_holes(result, FLANGE_Z), 'inlet_plenum', 'slategray')

def outlet():
    result = box(FLANGE_X, FLANGE_Y, FLANGE_Z)
    result += rect_loft((BODY_X, BODY_Y), (132,132), FLANGE_Z-.1, TRANSITION_Z-FLANGE_Z+.1)
    result += box(132,132,FLANGE_Z,TRANSITION_Z-FLANGE_Z)
    result -= loft([Plane.XY.offset(-1)*Rectangle(SEAT_X,SEAT_Y), Plane.XY.offset(TRANSITION_Z-FLANGE_Z+.1)*Circle(FAN_HOLE/2)])
    result -= cyl(FAN_HOLE, FLANGE_Z+2, TRANSITION_Z-FLANGE_Z-1)
    result = flange_holes(result, FLANGE_Z)
    return named(fan_holes(result, FLANGE_Z,TRANSITION_Z-FLANGE_Z),'outlet_plenum','slategray')

def gasket(label, z):
    ring=box(FILTER_X, FILTER_Y, 3, z) - box(SEAT_X, SEAT_Y, 5, z-1)
    return named(ring, label, 'black')

def fan_reference():
    p = box(FAN_FRAME, FAN_FRAME, FAN_DEPTH) - cyl(FAN_HOLE, FAN_DEPTH+2,-1)
    p = fan_holes(p,FAN_DEPTH)
    # Central hub reference, deliberately no rotor geometry or printable fan.
    p += cyl(45, FAN_DEPTH-8,4)
    return named(p, 'fan_reference_120x38', 'dimgray')

def assemble(exploded=False):
    base=holder()
    cap=inlet()
    # Joint models the removal direction after undoing flange screws.
    # This is NOT a permanently guided sliding latch.
    slide=LinearJoint('service_axis',base,Axis((0,0,HOLDER_Z),(0,0,1)),(0,100))
    mate=RigidJoint('flange_mate',cap,Location())
    slide.connect_to(mate,position=85 if exploded else 0)
    expected=HOLDER_Z+(85 if exploded else 0)
    assert abs(cap.bounding_box().min.Z-expected)<1e-5,cap.bounding_box()
    out=Pos(0,0,-(30 if exploded else 0))*Rot(180,0,0)*outlet()
    fz=SEAT_Z+3+(35 if exploded else 0)
    cartridge=named(box(FILTER_X,FILTER_Y,FILTER_Z,fz),'filter_reference_156x109x25','ivory')
    bottom=gasket('lower_gasket_reference',SEAT_Z)
    top=gasket('upper_gasket_reference',SEAT_Z+3+FILTER_Z+(35 if exploded else 0))
    fan=Pos(0,0,-TRANSITION_Z-FAN_DEPTH-(65 if exploded else 0))*fan_reference()
    model=Compound(label='compact_extractor_exploded' if exploded else 'compact_extractor_assembled',
                   children=[base,cap,out,cartridge,bottom,top,fan])
    return model

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path('build/compact-cad'))
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    results=[]
    for p in (holder(),inlet(),outlet()):
        assert p.is_valid and len(p.solids())==1,p.label
        size=p.bounding_box().size
        assert max(size.X,size.Y,size.Z)<=256
        results.append({'name':p.label,'bbox_mm':[round(v,3) for v in (size.X,size.Y,size.Z)],'valid_solid':True})
        assert export_step(p,args.output/(p.label+'.step'))
        assert export_stl(p,args.output/(p.label+'.stl'))
    for exploded in (False,True):
        model=assemble(exploded)
        assert all(child.is_valid for child in model.children)
        stem='exploded' if exploded else 'assembled'
        assert export_step(model,args.output/(stem+'.step'))
        assert export_gltf(model,args.output/(stem+'.glb'),binary=True,linear_deflection=.15)
        results.append({'name':stem,'parts':len(model.children),'service_travel_mm':85 if exploded else 0})
    (args.output/'validation.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))

if __name__=='__main__':
    main()
