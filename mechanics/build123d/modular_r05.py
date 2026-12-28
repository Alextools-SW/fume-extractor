"""R0.5 swappable radial cartridge module; geometry only, not a protective device.

Use a measured profile before fabricating. Millimeters. Reuses R0.4 CAD helpers.
A shared body, lid and 63 mm side port fit multiple profiles via two removable
adapters. If a cartridge exceeds the body envelope, generate a different body
family; the side port remains common.
"""
from pathlib import Path
import argparse
import json
from dataclasses import dataclass
from itertools import combinations
from math import ceil, cos, sin, tau, pi, isfinite
from build123d import (
    Align, Axis, Box, Color, Compound, LinearJoint, RigidJoint,
    Location, Pos, Rot, export_gltf, export_step, export_stl,
)
from cylindrical_r04 import cyl, ring, conical, verify_stl

ALIGN = (Align.CENTER, Align.CENTER, Align.MIN)
FLOOR = 5
SEAL_H = 2  # assumed compressed stack; order gasket stock after measuring
TOP_ADAPTER_H = 24
LID_BORE = 80
TOP_INTERFACE_OD = 110
PORT_OD, PORT_ID = 63, 56
PORT_Z, SIDE_PLATE = 50, 84
SIDE_PITCH = 68
FLANGE_H = 6
FLOOR_PILOT_OD, FLOOR_PILOT_H = 70, 3
LID_LOCATOR_H = 4
BODY_WALL = 4
BODY_MIN_ID = 178
MAX_PRINT = 250  # conservative nominal P1S part bounding box limit

@dataclass(frozen=True)
class Filter:
    name: str
    od: float
    id: float
    h: float
    status: str
    # Filter gasket dimensions require actual rigid end-seal land measurement.
    # Default nominal rings deliberately kept clear of nominal OD and ID.
    seal_od: float
    seal_id: float

PROFILES = {
    'vhbw': Filter('vhbw',131,85,93,'published envelope; seal lands provisional',129,87),
    'airtok': Filter('airtok',141,91,155,'published envelope; seal lands provisional',139,93),
}

@dataclass(frozen=True)
class Shell:
    inner: float
    height: float
    @property
    def outer(self): return self.inner+2*BODY_WALL
    @property
    def flange(self): return self.outer+28
    @property
    def pcd(self): return self.outer+14
    @property
    def side_x(self): return self.outer/2+4
    @property
    def cap_z(self): return self.height+SEAL_H

def named(part,label,colour):
    part.label,part.color=label,Color(colour)
    return part

def x_cyl(d,length,x,z,y=0):
    return Pos(x,y,z)*Rot(0,90,0)*cyl(d,length)

def flange_holes(p,s,depth,z):
    for i in range(6):
        a=tau*i/6+pi/6
        p-=Pos(s.pcd/2*cos(a),s.pcd/2*sin(a),0)*cyl(4.5,depth+2,z-1)
    return p

def validate_measurements(f):
    if not all(isinstance(v,(int,float)) and not isinstance(v,bool) and isfinite(v) and v>0 for v in (f.od,f.id,f.h,f.seal_od,f.seal_id)):
        raise ValueError('all five measured dimensions must be positive finite numbers; null means not measured')

def shell_for(f, family='shared'):
    validate_measurements(f)
    # Two real cartridge envelopes use the SAME standard 178mm-ID shell.
    # Taller shell can hold either; compact version minimizes small-filter height.
    if family=='shared':
        return Shell(178,200)
    if family=='compact':
        return Shell(max(BODY_MIN_ID,ceil((f.od+20)/2)*2),max(136,ceil((f.h+45)/2)*2))
    raise ValueError(f'unknown shell family {family}')

def stack(f,s):
    validate_measurements(f)
    if not (120<=f.od and 58<=f.id<f.od-12 and f.h>20):
        raise ValueError('unsupported filter dimensions; redesign adapter if needed')
    if not (f.id+1<=f.seal_id<f.seal_od-6 and f.seal_od<=f.od-1):
        raise ValueError('seal ring must lie on measured rigid end face')
    bore_at_shoulder=f.id+(LID_BORE-f.id)*(TOP_ADAPTER_H-5-4.9)/(TOP_ADAPTER_H+.1-4.9)
    if TOP_INTERFACE_OD-bore_at_shoulder<6:
        raise ValueError('upper reducer wall below 3 mm; redesign common interface')
    if f.od+20>s.inner:
        raise ValueError('insufficient nominal radial dirty-side clearance')
    if max(s.flange,s.height)>MAX_PRINT or s.height<100:
        raise ValueError('shell outside conservative P1S envelope; split redesign needed')
    # Cap face -> upper interface gasket -> upper adapter -> upper filter gasket
    # -> filter -> lower filter gasket -> pedestal top.
    top_adapter_z=s.cap_z-SEAL_H-TOP_ADAPTER_H
    filter_z=top_adapter_z-SEAL_H-f.h
    pedestal_top=filter_z-SEAL_H
    stand_h=pedestal_top-FLOOR
    if stand_h<10:
        raise ValueError('insufficient pedestal height; select taller shell')
    return stand_h,filter_z,top_adapter_z

def chamber(s):
    p=cyl(s.outer,s.height)+cyl(s.flange,FLANGE_H,s.height-FLANGE_H)
    p-=cyl(s.inner,s.height-FLOOR+1,FLOOR)
    # Flat universal side face; detachable spigot keeps large shell printable.
    p+=Pos(s.side_x-13,0,PORT_Z)*Box(26,SIDE_PLATE,SIDE_PLATE)
    p-=cyl(s.inner,s.height-FLOOR+1,FLOOR)
    p-=x_cyl(PORT_ID,s.side_x+1,0,PORT_Z)
    # Blind insert pockets separate from gasket; provisional, actual insert TBD.
    for y in (-SIDE_PITCH/2,SIDE_PITCH/2):
        for z in (PORT_Z-SIDE_PITCH/2,PORT_Z+SIDE_PITCH/2):
            p-=x_cyl(5.2,8.1,s.side_x-8,z,y)
    p+=cyl(FLOOR_PILOT_OD,FLOOR_PILOT_H+.1,FLOOR-.1)
    return named(flange_holes(p,s,FLANGE_H,s.height-FLANGE_H),'shared_chamber','steelblue')

def cap(s):
    p=cyl(s.flange,5)
    p+=ring(117,112,LID_LOCATOR_H+.1,-LID_LOCATOR_H)
    p+=conical(90,PORT_OD,4.9,28)
    p+=cyl(PORT_OD,20,27.9)
    p-=cyl(LID_BORE,7,-1)
    p-=conical(LID_BORE,PORT_ID,4.9,28.1)
    p-=cyl(PORT_ID,22,27.9)
    return named(flange_holes(p,s,5,0),'shared_clean_cap','slategray')

def inlet_port():
    p=Box(SIDE_PLATE,SIDE_PLATE,6,align=ALIGN)+cyl(PORT_OD,25,5.9)
    p-=cyl(PORT_ID,33,-1)
    for x in (-SIDE_PITCH/2,SIDE_PITCH/2):
        for y in (-SIDE_PITCH/2,SIDE_PITCH/2):
            p-=Pos(x,y,0)*cyl(4.5,8,-1)
    return named(p,'shared_side_spigot','slategray')

def pedestal(f,h):
    # Closed top blocks axial bypass. Tube underneath fits central floor pilot.
    p=ring(86,72,h-6+.1)+cyl(f.od+7,6,h-6)
    p+=ring(f.od+7,f.od+2,4.1,h-.1)
    return named(p,'filter_lower_adapter','orange')

def reducer(f):
    # Lower seal locates on filter rim; top common interface on lid gasket.
    p=cyl(f.od+7,5)
    p+=conical(f.od+7,TOP_INTERFACE_OD,4.9,TOP_ADAPTER_H-5)
    p+=cyl(TOP_INTERFACE_OD,5.1,TOP_ADAPTER_H-5-.1)
    p+=ring(f.od+7,f.od+2,4.1,-4)
    p-=cyl(f.id,7,-1)
    p-=conical(f.id,LID_BORE,4.9,TOP_ADAPTER_H+.1)
    return named(p,'filter_upper_adapter','orange')

def gasket(od,id_,z,label):
    return named(ring(od,id_,SEAL_H,z),label,'darkgray')

def pose(f,s,exploded=False):
    h,fz,az=stack(f,s)
    chamber_part=chamber(s)
    bottom=Pos(0,0,FLOOR)*pedestal(f,h)
    lower=gasket(f.seal_od,f.seal_id,fz-SEAL_H,'lower_filter_seal')
    cartridge=named(ring(f.od,f.id,f.h,fz),'cartridge_reference','ivory')
    upper=gasket(f.seal_od,f.seal_id,fz+f.h,'upper_filter_seal')
    adapter=Pos(0,0,az)*reducer(f)
    clean_seal=gasket(108,82,s.cap_z-SEAL_H,'clean_interface_seal')
    housing_seal=gasket(s.outer+4,s.inner,s.height,'housing_seal')
    lid=cap(s)
    slide=LinearJoint('service_axis',chamber_part,Axis((0,0,s.cap_z),(0,0,1)),(0,300))
    mate=RigidJoint('cap_mate',lid,Location())
    slide.connect_to(mate,position=280 if exploded else 0)
    port=Pos(s.side_x+SEAL_H,0,PORT_Z)*Rot(0,90,0)*inlet_port()
    portseal=Pos(s.side_x,0,PORT_Z)*Rot(0,90,0)*gasket(72,56,0,'side_port_seal')
    if exploded:
        # Keep axial service path clear above actual shell; offsets are illustrative,
        # not a guided mechanism. Radial inlet is shown separated independently.
        lifts=[s.height+12,s.height+32,s.height+48,s.height+68,s.height+92,s.height+110]
        bottom=Pos(0,0,lifts[0])*bottom
        lower=Pos(0,0,lifts[1])*lower
        cartridge=Pos(0,0,lifts[2])*cartridge
        upper=Pos(0,0,lifts[3])*upper
        adapter=Pos(0,0,lifts[4])*adapter
        clean_seal=Pos(0,0,lifts[5])*clean_seal
        # Translate lid and housing seal above top adapter even in tall shell.
        lid=Pos(0,0,s.height+160-280)*lid
        housing_seal=Pos(0,0,s.height+137)*housing_seal
        port=Pos(35,0,0)*port
        portseal=Pos(15,0,0)*portseal
    return Compound(label='r05_exploded' if exploded else 'r05_assembled',
                    children=[chamber_part,bottom,lower,cartridge,upper,adapter,clean_seal,housing_seal,lid,portseal,port])

def export_variant(f,s,out):
    h,fz,az=stack(f,s)
    out.mkdir(parents=True,exist_ok=True)
    data={'filter':f.__dict__,'shell':s.__dict__,'stand_height_mm':h,
          'print_parts':[],'assemblies':[]}
    for p in (chamber(s),cap(s),inlet_port(),pedestal(f,h),reducer(f)):
        assert p.is_valid and len(p.solids())==1,p.label
        bb=p.bounding_box().size
        assert max(bb)<=MAX_PRINT,(p.label,bb)
        assert export_step(p,out/(p.label+'.step'))
        assert export_stl(p,out/(p.label+'.stl'),tolerance=.08,angular_tolerance=.15)
        data['print_parts'].append({'part':p.label,'bbox_mm':[round(x,3) for x in bb],
                                    'valid_single_solid':True,**verify_stl(out/(p.label+'.stl'))})
    for exploded in (False,True):
        a=pose(f,s,exploded)
        assert all(p.is_valid for p in a.children)
        overlaps=[]
        for p,q in combinations(a.children,2):
            inter=p&q
            vol=sum(t.volume for t in inter.solids()) if inter else 0
            if vol>.01: overlaps.append([p.label,q.label,round(vol,4)])
        assert not overlaps,overlaps
        stem='exploded' if exploded else 'assembled'
        assert export_step(a,out/(stem+'.step'))
        assert export_gltf(a,out/(stem+'.glb'),binary=True,linear_deflection=.16)
        data['assemblies'].append({'name':stem,'parts':len(a.children),
                                   'bbox_mm':[round(x,3) for x in a.bounding_box().size],
                                   'positive_volume_intersections':overlaps})
    (out/'validation.json').write_text(json.dumps(data,indent=2)+'\n')
    print(f.name,s,data['assemblies'],flush=True)
    return data

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path('build/modular-r05'))
    parser.add_argument('--profile',choices=['all',*PROFILES,'custom'],default='all')
    parser.add_argument('--family',choices=['shared','compact'],default='shared')
    parser.add_argument('--measurements',type=Path,help='JSON with od, id, h, seal_od, seal_id from measured rigid end faces')
    args=parser.parse_args()
    if args.profile=='custom':
        if not args.measurements: parser.error('custom needs measured geometry JSON')
        m=json.loads(args.measurements.read_text())
        f=Filter(m.get('name','custom'),m['od'],m['id'],m['h'],'user measurement; verify fit',m['seal_od'],m['seal_id'])
        try:
            export_variant(f,shell_for(f,args.family),args.output/'custom')
        except ValueError as exc:
            parser.error(str(exc))
    elif args.profile=='all':
        for f in PROFILES.values():
            export_variant(f,shell_for(f,'shared'),args.output/(f.name+'-shared'))
        export_variant(PROFILES['vhbw'],shell_for(PROFILES['vhbw'],'compact'),args.output/'vhbw-compact')
    else:
        f=PROFILES[args.profile]
        export_variant(f,shell_for(f,args.family),args.output/(f.name+'-'+args.family))

if __name__=='__main__':
    main()
