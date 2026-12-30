"""Low-cost direct-mount filter housing and interchangeable hose nozzles.
build123d 0.10.0. Measured cartridge with integral foam rings. Compression target provisional.
User-measured corner mounting pattern; actual post clearance and gasket fit pending.
No 33 mm through-holes used. Only clean-air geometry prototype, no protective claims.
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
SEAL=2 # housing and fan gaskets only, assumed compressed thickness
FOAM_PROTRUSION=.5 # user measurement above each plastic rim
FOAM_COMPRESSION=.25 # target per face; verify fit/compression
FOAM_REMAINING=FOAM_PROTRUSION-FOAM_COMPRESSION
WALL=4
FAN_INLET=76.7
FAN_BORE=78
# Photograph/intake-facing coordinates: (-52.5,-47.5), (+52.5,-47.5),
# (+52.5,+57.5). Fan flipped around X to place inlet down; cap viewed from above.
FAN_MOUNTS=((-52.5,47.5),(52.5,47.5),(52.5,-57.5))
FACE_Z=25
FAN_BASE_HEIGHT=33
POST_TOP=FACE_Z+SEAL+FAN_BASE_HEIGHT
POST_OD=12
POST_PILOT=3.3 # drill/tap M4 after test; not a clearance hole
POST_PILOT_DEPTH=12
FAN_BOX=(120,120,33)

@dataclass(frozen=True)
class Filter:
    od: float=131.75
    id: float=86.92
    h: float=92.77
    seal_od: float=129.75
    seal_id: float=88.92 # provisional only; verify rigid end faces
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
    def shell_h(self): return FLOOR+self.f.h-2*FOAM_COMPRESSION-SEAL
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
    # Three hard stops outside the housing gasket and bolt holes fix nominal
    # cap gap, preventing arbitrary extra compression when bolts are tightened.
    for i in range(3):
        a=math.tau*i/3
        r=g.flange/2-5
        p+=Pos(r*math.cos(a),r*math.sin(a),0)*cyl(6,SEAL+.1,g.shell_h-.1)
    return named(flange_holes(p,g,g.shell_h-6,6),'budget_chamber','steelblue')

def direct_cap(g):
    f=g.f
    p=cyl(g.flange,5)
    p+=ring(f.od+7,f.od+2,4.1,-4)
    p+=conical(max(f.id+20,100),100,4.9,FACE_Z)
    p-=cyl(f.id,7,-1)
    p-=conical(f.id,FAN_BORE,4.9,FACE_Z+.1)
    # Three slender solid external posts. Blind tapped holes stop well above the cap.
    for x,y in FAN_MOUNTS:
        p+=Pos(x,y,0)*cyl(POST_OD,POST_TOP-4.9,4.9)
        p-=Pos(x,y,0)*cyl(POST_PILOT,POST_PILOT_DEPTH+1,POST_TOP-POST_PILOT_DEPTH)
    return named(flange_holes(p,g,0,5),'budget_direct_fan_cap','slategray')

def coupon():
    # Pattern coupon offered against rear mounting face; NOT a post clearance test.
    # Bore marks intake center projected onto base, which has no airflow opening.
    p=ring(100,FAN_BORE,4)
    for x,y in FAN_MOUNTS:
        l=math.hypot(x,y)
        p+=Pos(x/2,y/2,0)*Rot(0,0,math.degrees(math.atan2(y,x)))*Box(l,14,4,align=ALIGN)
        p+=Pos(x,y,0)*cyl(POST_OD,4)
    p-=cyl(FAN_BORE,6,-1)
    for x,y in FAN_MOUNTS:
        p-=Pos(x,y,0)*cyl(4.5,6,-1)
    return named(p,'fan_inlet_fit_coupon','gold')

def post_coupon():
    # Hold against physical housing corner, check 33 mm clear length, tap test.
    p=cyl(POST_OD,FAN_BASE_HEIGHT)
    p-=cyl(POST_PILOT,POST_PILOT_DEPTH+1,FAN_BASE_HEIGHT-POST_PILOT_DEPTH)
    return named(p,'corner_post_clearance_coupon','gold')

def filter_fit_coupon(f):
    # Small open test seat reproduces the cap's locator rim and opening;
    # gasket seal land is NOT validated by this rigid part.
    p=ring(f.od+7,f.id,2)
    p+=ring(f.od+7,f.od+2,4.1,1.9)
    return named(p,'filter_seat_fit_coupon','gold')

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
    lower=named(ring(f.seal_od,f.seal_id,FOAM_REMAINING,FLOOR),'integrated_lower_foam_reference','darkgray')
    rigid_h=f.h-2*FOAM_PROTRUSION
    filt=named(ring(f.od,f.id,rigid_h,FLOOR+FOAM_REMAINING),'filter_reference','ivory')
    upper=named(ring(f.seal_od,f.seal_id,FOAM_REMAINING,FLOOR+FOAM_REMAINING+rigid_h),'integrated_upper_foam_reference','darkgray')
    gasket=named(ring(g.outer+5,g.inner,SEAL,g.shell_h),'housing_gasket','darkgray')
    lid=Pos(0,0,g.cap_z)*direct_cap(g)
    fan_gasket=named(ring(94,FAN_BORE,SEAL,g.cap_z+FACE_Z),'fan_face_gasket','darkgray')
    # Simplified reference only: rear plate + cylindrical body, not actual volute.
    # Does not establish post-to-real-housing clearance.
    z=g.cap_z+FACE_Z+SEAL
    fan=cyl(108,FAN_BASE_HEIGHT+.1,z)
    fan+=Pos(0,-5,0)*Box(120,120,2,align=ALIGN).translate((0,0,z+FAN_BASE_HEIGHT))
    fan-=cyl(FAN_BORE,FAN_BASE_HEIGHT+4,z-1)
    for x,y in FAN_MOUNTS:
        fan-=Pos(x,y,0)*cyl(4.5,4,z+FAN_BASE_HEIGHT-1)
    fan=named(fan,'fan_envelope_reference','dimgray')
    if exploded:
        lower=Pos(0,0,g.shell_h+40)*lower
        filt=Pos(0,0,g.shell_h+40)*filt
        upper=Pos(0,0,g.shell_h+40)*upper
        gasket=Pos(0,0,g.shell_h+82)*gasket
        lid=Pos(0,0,g.shell_h+105)*lid
        fan_gasket=Pos(0,0,g.shell_h+166)*fan_gasket
        fan=Pos(0,0,g.shell_h+191)*fan
    return Compound(label='exploded' if exploded else 'assembled',children=[base,lower,filt,upper,gasket,lid,fan_gasket,fan])

def write_part(p,out):
    assert p.is_valid and len(p.solids())==1,p.label
    dims=p.bounding_box().size
    assert max(dims)<=250,(p.label,dims)
    if p.label not in ('budget_chamber','fan_inlet_fit_coupon','exhaust_fit_coupon','corner_post_clearance_coupon'):
        assert sum(s.volume for s in (p&cyl(10,200,-10)).solids())<.01,(p.label,'axial flow obstructed')
    assert export_step(p,out/(p.label+'.step'))
    assert export_stl(p,out/(p.label+'.stl'),tolerance=.08,angular_tolerance=.15)
    return {'name':p.label,'bbox_mm':[round(v,3) for v in dims],'single_valid_solid':True,**verify_stl(out/(p.label+'.stl'))}

def main():
    global PORT_OD, PORT_ID
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path('build/budget-r073'))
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
    parts=[tub(g),direct_cap(g),wide(),focused(),coupon(),post_coupon(),filter_fit_coupon(f),exhaust,coupon_out]
    report={'filter_dimensions':asdict(f),'filter_envelope_user_measured':args.filter_json is None,'filter_foam_integrated_both_ends':True,'foam_protrusion_each_mm':FOAM_PROTRUSION,'foam_target_compression_each_mm':FOAM_COMPRESSION,'filter_face_gap_mm':round(g.cap_z-FLOOR,3),'filter_sealing_tested':False,'filter_locator_radial_clearance_mm':1.0,'housing_and_fan_gasket_compressed_thickness_assumed_mm':SEAL,'port_od_mm':PORT_OD,'port_id_mm':PORT_ID,
            'fan_user_measurements':{'base_mm':[120,120],'intake_diameter_mm':76.7,'corner_pitch_mm':[105,105],'intake_center_from_left_and_bottom_mm':[60,55],'corner_hole_diameter_mm':4.5,'mount_plane_to_intake_mm':33,'cap_mounts_mm':FAN_MOUNTS,'post_clearance_verified':False},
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
