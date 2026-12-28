"""Low-cost direct-mount filter housing and interchangeable hose nozzles.
build123d 0.10.0. Filter geometry provisional until exact ASIN is measured.
M-FAN DB12032B24HA inlet face center relative to mount holes is approximate;
test coupon first. Only clean-air geometry prototype, no protective claims.
"""
from pathlib import Path
from dataclasses import dataclass, asdict
from itertools import combinations
import argparse, json, math
from build123d import Align, Box, Rectangle, Circle, Plane, Pos, Rot, Compound, loft, export_step, export_stl, export_gltf
from cylindrical_r04 import cyl, ring, conical, named, verify_stl

ALIGN=(Align.CENTER,Align.CENTER,Align.MIN)
PORT_OD=50
PORT_ID=44
FLOOR=5
SEAL=2
WALL=4
FAN_INLET=74.5
FAN_BORE=76
FAN_MOUNTS=((-52.5,-47.8),(52.5,-47.8),(52.5,57.5)) # approximate center offset, verify
FACE_Z=25
HARDWARE_CLEAR=7
FAN_BOX=(120,120,32)

@dataclass(frozen=True)
class Filter:
    od: float=131
    id: float=85
    h: float=93
    seal_od: float=129
    seal_id: float=87
    def validate(self):
        if not all(isinstance(v,(float,int)) and not isinstance(v,bool) and math.isfinite(v) and v>0 for v in asdict(self).values()):
            raise ValueError("all dimensions must be finite positive numbers")
        if not (90<=self.od<=160 and 70<=self.id<self.od-12 and 50<=self.h<=140 and self.id+1<=self.seal_id<self.seal_od-6 and self.seal_od<=self.od-1):
            raise ValueError("unsupported filter or seal geometry; revise design")

@dataclass(frozen=True)
class Geometry:
    f: Filter
    @property
    def inner(self): return self.f.od+20
    @property
    def outer(self): return self.inner+2*WALL
    @property
    def flange(self): return max(self.outer+24,184)
    @property
    def pcd(self): return self.flange-14
    @property
    def shell_h(self): return FLOOR+SEAL+self.f.h+SEAL-SEAL
    @property
    def cap_z(self): return self.shell_h+SEAL
    @property
    def port_x(self): return self.outer/2+27
    @property
    def port_z(self): return self.shell_h/2

def x_cyl(d,l,x,z):
    return Pos(x,0,z)*Rot(0,90,0)*cyl(d,l)

def flange_holes(p,g,z,h):
    for i in range(6):
        a=math.tau*i/6+math.pi/6
        p-=Pos(g.pcd/2*math.cos(a),g.pcd/2*math.sin(a),0)*cyl(4.5,h+2,z-1)
    return p

def tub(g):
    f=g.f
    p=cyl(g.outer,g.shell_h)+cyl(g.flange,6,g.shell_h-6)
    p+=cyl(g.flange,5) # wide stable foot
    p+=x_cyl(PORT_OD, g.port_x-(g.outer/2-12),g.outer/2-12,g.port_z)
    p-=cyl(g.inner,g.shell_h-FLOOR+1,FLOOR)
    p-=x_cyl(PORT_ID,g.port_x+1,0,g.port_z)
    p+=ring(f.od+7,f.od+2,4.1,FLOOR-.1)
    # Optional bottom base screws, outside shell wall (not into air chamber).
    for y in (-1,1):
        p-=Pos(0,y*(g.flange/2-6),0)*cyl(4.5,7,-1)
    return named(flange_holes(p,g,g.shell_h-6,6),'budget_chamber','steelblue')

def fan_face():
    # Shelf / central gland, arm pads above lid, room below to hold M4 nuts.
    # Rotate fan to match drawing; pass coupon before printing full cap.
    p=ring(105,FAN_BORE,6,FACE_Z-6)
    for x,y in FAN_MOUNTS:
        l=math.hypot(x,y)
        p+=Pos(x/2,y/2,FACE_Z-6)*Rot(0,0,math.degrees(math.atan2(y,x)))*Box(l,18,6,align=ALIGN)
        p+=Pos(x,y,0)*cyl(19,6,FACE_Z-6)
    p-=cyl(FAN_BORE,8,FACE_Z-7)
    for x,y in FAN_MOUNTS:
        p-=Pos(x,y,0)*cyl(HARDWARE_CLEAR,8,FACE_Z-7)
    return p

def direct_cap(g):
    f=g.f
    p=cyl(g.flange,5)
    p+=ring(f.od+7,f.od+2,4.1,-4)
    p+=conical(max(f.id+20,105),105,4.9,FACE_Z-5.9)
    p+=fan_face()
    p-=cyl(f.id,7,-1)
    p-=conical(f.id,FAN_BORE,4.9,FACE_Z-5.9)
    p-=cyl(FAN_BORE,8,FACE_Z-6)
    return named(flange_holes(p,g,0,5),'budget_direct_fan_cap','slategray')

def coupon():
    return named(Pos(0,0,6-FACE_Z)*fan_face(),'fan_inlet_fit_coupon','gold')

def nozzle(mouth,wall=3,h=70,flange=0,label='nozzle'):
    # Hose male spigot at z=0. Mouth opens upwards. In use cover printed
    # mouth with heat-appropriate metal end / keep it away from hot tools.
    # Rectangular smooth transition; common 50 mm ID hose takes both spigots.
    a,b=mouth
    p=loft([Plane.XY.offset(0)*Circle(PORT_OD/2),
            Plane.XY.offset(25)*Circle(PORT_OD/2),
            Plane.XY.offset(h)*Rectangle(a+2*wall,b+2*wall),
            Plane.XY.offset(h+5)*Rectangle(a+2*wall+2*flange,b+2*wall+2*flange)],ruled=True)
    cavity=loft([Plane.XY.offset(-1)*Circle(PORT_ID/2),
                 Plane.XY.offset(25)*Circle(PORT_ID/2),
                 Plane.XY.offset(h)*Rectangle(a,b),
                 Plane.XY.offset(h+6)*Rectangle(a,b)],ruled=True)
    p-=cavity
    return named(p,label,'orange')

def wide(): return nozzle((140,75),h=78,flange=5,label='wide_hood_140x75')
def focused(): return nozzle((55,35),h=52,flange=3,label='focused_hood_55x35')

def outlet():
    # M-FAN drawing: outlet nominal thickness 32, depth across opening 61.4;
    # interior 28 x 56.7. 4 mm insertion assumed; retention and rim unverified.
    outer=(40,69.4); passage=(28.8,57.5); socket=(32.8,62.2)
    p=loft([Plane.XY.offset(0)*Rectangle(*outer),Plane.XY.offset(7)*Rectangle(*outer),
            Plane.XY.offset(50)*Circle(PORT_OD/2),Plane.XY.offset(75)*Circle(PORT_OD/2)],ruled=True)
    cavity=loft([Plane.XY.offset(-1)*Rectangle(*passage),Plane.XY.offset(7)*Rectangle(*passage),
                 Plane.XY.offset(50)*Circle(PORT_ID/2),Plane.XY.offset(76)*Circle(PORT_ID/2)],ruled=True)
    p-=cavity
    p-=Pos(0,0,-1)*Box(*socket,5,align=ALIGN)
    return named(p,'optional_exhaust_adapter','orange')

def assembly(g,exploded=False):
    f=g.f
    base=tub(g)
    lower=named(ring(f.seal_od,f.seal_id,SEAL,FLOOR),'lower_filter_gasket','darkgray')
    filt=named(ring(f.od,f.id,f.h,FLOOR+SEAL),'filter_reference','ivory')
    upper=named(ring(f.seal_od,f.seal_id,SEAL,FLOOR+SEAL+f.h),'upper_filter_gasket','darkgray')
    gasket=named(ring(g.outer+5,g.inner,SEAL,g.shell_h),'housing_gasket','darkgray')
    lid=Pos(0,0,g.cap_z)*direct_cap(g)
    fan_gasket=named(ring(96,FAN_BORE,SEAL,g.cap_z+FACE_Z),'fan_face_gasket','darkgray')
    # Bounding box only: represents reserved purchased fan space, no impeller.
    fan=named(Pos(0,0,g.cap_z+FACE_Z+SEAL)*Box(*FAN_BOX,align=ALIGN)-cyl(FAN_BORE,32,g.cap_z+FACE_Z+SEAL),'fan_envelope_reference','dimgray')
    if exploded:
        lower=Pos(0,0,g.shell_h+15)*lower
        filt=Pos(0,0,g.shell_h+40)*filt
        upper=Pos(0,0,g.shell_h+65)*upper
        gasket=Pos(0,0,g.shell_h+82)*gasket
        lid=Pos(0,0,g.shell_h+105)*lid
        fan_gasket=Pos(0,0,g.shell_h+130)*fan_gasket
        fan=Pos(0,0,g.shell_h+155)*fan
    return Compound(label='exploded' if exploded else 'assembled',children=[base,lower,filt,upper,gasket,lid,fan_gasket,fan])

def write_part(p,out):
    assert p.is_valid and len(p.solids())==1,p.label
    dims=p.bounding_box().size
    assert max(dims)<=250,(p.label,dims)
    if p.label not in ('budget_chamber','fan_inlet_fit_coupon','exhaust_fit_coupon'):
        assert sum(s.volume for s in (p&cyl(10,200,-10)).solids())<.01,(p.label,'axial flow obstructed')
    assert export_step(p,out/(p.label+'.step'))
    assert export_stl(p,out/(p.label+'.stl'),tolerance=.08,angular_tolerance=.15)
    return {'name':p.label,'bbox_mm':[round(v,3) for v in dims],'single_valid_solid':True,**verify_stl(out/(p.label+'.stl'))}

def main():
    global PORT_OD, PORT_ID
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path('build/budget-r07'))
    parser.add_argument('--filter-json',type=Path,help='od,id,h,seal_od,seal_id in mm, measured')
    parser.add_argument('--hose-od',type=float,default=50,help='male spigot OD equals measured hose-end ID; 32 to 63 mm')
    args=parser.parse_args()
    if not math.isfinite(args.hose_od) or not 32<=args.hose_od<=63: parser.error('hose OD must be within 32–63 mm')
    PORT_OD=args.hose_od
    PORT_ID=PORT_OD-6
    f=Filter(**json.loads(args.filter_json.read_text())) if args.filter_json else Filter()
    f.validate()
    g=Geometry(f)
    out=args.output
    out.mkdir(parents=True,exist_ok=True)
    exhaust=outlet()
    coupon_out=named(exhaust&Box(150,150,7,align=ALIGN),'exhaust_fit_coupon','gold')
    parts=[tub(g),direct_cap(g),wide(),focused(),coupon(),exhaust,coupon_out]
    report={'filter_dimensions':asdict(f),'filter_exact_ASIN_measured':False,'port_od_mm':PORT_OD,'port_id_mm':PORT_ID,
            'parts':[write_part(p,out) for p in parts],'assemblies':[]}
    for ex in [False,True]:
        a=assembly(g,ex)
        overlaps=[]
        for p,q in combinations(a.children,2):
            c=p&q
            vol=sum(s.volume for s in c.solids()) if c else 0
            if vol>.01: overlaps.append((p.label,q.label,round(vol,4)))
        assert not overlaps,overlaps
        n='exploded' if ex else 'assembled'
        assert export_step(a,out/(n+'.step'))
        assert export_gltf(a,out/(n+'.glb'),binary=True,linear_deflection=.16)
        report['assemblies'].append({'state':n,'bbox_mm':[round(v,3) for v in a.bounding_box().size],'positive_volume_overlaps':overlaps})
    kit=Compound(label='Interchangeable nozzle kit',children=[wide(),Pos(180,0,0)*focused()])
    assert export_gltf(kit,out/'nozzles.glb',binary=True,linear_deflection=.16)
    (out/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report,flush=True)
if __name__=='__main__': main()
