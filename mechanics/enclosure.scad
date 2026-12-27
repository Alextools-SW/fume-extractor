// Fume Extractor rev 0.1 + budget experiments rev 0.2 — prototype only. All dimensions mm.
// Export: openscad -o build/hepa_chamber.stl -D 'part="hepa_chamber"' mechanics/enclosure.scad
part = "assembly";
$fn=72;

// Published filter bounding box; actual shape, seal surface and thickness must be measured.
filter_w=207;
filter_h=57;
clearance=1.5;         // total lateral allowance
bore=filter_w+clearance;
body=bore+7.5;         // 216 mm, 3.75 mm external wall
flange=238;           // 9 mm margin per side on nominal 256 bed
corner_clip=14;       // reduces proximity to bed exclusions; verify in slicer
flange_t=5;
bolt_offset=113;
bolt_side=72;
bolt_d=4.5;
seat_open=193;         // provisional; verify filter perimeter width before full print
hepa_h=66;            // 5 mm seat + 57 filter + 4 mm compressed seal/gasket stack
carbon_h=40;          // 30 mm media bed after two 5 mm interface transitions (nominal)
pre_h=12;
port_id=56;
port_od=63;
port_len=22;
inlet_h=90;           // taper + spigot
outlet_h=72;
adapter_side=140;
adapter_bolt=62;
fan_hole=80;          // placeholder until physical blower intake verified
eps=.03;

module octagon(w,c) {
  h=w/2;
  polygon([[-h+c,-h],[h-c,-h],[h,-h+c],[h,h-c],
           [h-c,h],[-h+c,h],[-h,h-c],[-h,-h+c]]);
}
module profile(w,c,h,z=0) {
  translate([0,0,z]) linear_extrude(height=h) octagon(w,c);
}
module sq(w,h,z=0) {
  translate([0,0,z]) linear_extrude(height=h) square(w,center=true);
}
module holes(h,z=0) {
  for (p=[[bolt_offset,bolt_side],[bolt_offset,-bolt_side],
          [-bolt_offset,bolt_side],[-bolt_offset,-bolt_side],
          [bolt_side,bolt_offset],[-bolt_side,bolt_offset],
          [bolt_side,-bolt_offset],[-bolt_side,-bolt_offset]])
    translate([p[0],p[1],z-eps]) cylinder(d=bolt_d,h=h+2*eps);
}
module small_holes(h,z=0){
  for(x=[-adapter_bolt,adapter_bolt],y=[-adapter_bolt,adapter_bolt])
    translate([x,y,z-eps]) cylinder(d=bolt_d,h=h+2*eps);
}
// Full-width flange with replaceable gasket between modules.
module flange_ring(open=bore,h=flange_t){
  difference(){profile(flange,corner_clip,h);sq(open,h+2*eps,-eps);holes(h);}
}
// Open ring with bottom/top flanges; top expands at ~45°, keeping unsupported span small.
// Short rings cannot fit both ramps: use the maximum ramp that fits.
module stage(h,seat=0){
  ramp=min((flange-body)/2,(h-2*flange_t)/2);
  difference(){
    union(){
      profile(flange,corner_clip,flange_t);
      profile(flange,corner_clip,flange_t,h-flange_t);
      if(ramp>eps){
        hull(){ profile(flange,corner_clip,eps,flange_t-eps);
                profile(body,4,eps,flange_t+ramp); }
        hull(){ profile(body,4,eps,h-flange_t-ramp);
                profile(flange,corner_clip,eps,h-flange_t); }
      }
      profile(body,4,max(eps,h-2*(flange_t+ramp)),flange_t+ramp);
    }
    sq(bore,h+2*eps,seat?flange_t:-eps);
    if(seat) sq(seat_open,flange_t+2*eps,-eps);
    holes(h);
  }
}
// Grid supports replaceable mesh / filter pad. Not a filter itself.
// Correctly centered ribs across full opening; the mesh is captured in the flange joint.
module support_grid(){
  union(){
    flange_ring(bore);
    for(x=[-90:30:90]) translate([x-1.5,-bore/2-.2,0]) cube([3,bore+.4,flange_t]);
    for(y=[-90:30:90]) translate([-bore/2-.2,y-1.5,0]) cube([bore+.4,3,flange_t]);
  }
}
// 63 mm hose ID inlet (56 mm bore), print large flange on bed.
module inlet(){
  neck_z=inlet_h-port_len;
  difference(){
    union(){
      profile(flange,corner_clip,flange_t);
      hull(){sq(body,eps,flange_t-eps);
             translate([0,0,neck_z]) cylinder(d=port_od,h=eps);}
      translate([0,0,neck_z-eps]) cylinder(d=port_od,h=port_len+eps);
      // low retention bead; hose clamp required
      translate([0,0,inlet_h-5]) cylinder(d=port_od+2,h=2);
    }
    hull(){sq(bore,eps,-eps);
           translate([0,0,neck_z]) cylinder(d=port_id,h=eps);}
    translate([0,0,neck_z-eps]) cylinder(d=port_id,h=port_len+2*eps);
    holes(flange_t);
  }
}
// Discharge transition from filter towards modular blower flange.
// Printed with large flange on the bed, flipped during assembly.
module outlet(){
  top=outlet_h-flange_t;
  difference(){
    union(){
      profile(flange,corner_clip,flange_t);
      hull(){sq(body,eps,flange_t-eps); sq(adapter_side,eps,top);}
      sq(adapter_side,flange_t,top);
    }
    hull(){sq(bore,eps,-eps); translate([0,0,top]) cylinder(d=fan_hole,h=eps);}
    translate([0,0,top-eps]) cylinder(d=fan_hole,h=flange_t+2*eps);
    holes(flange_t);
    small_holes(flange_t,top);
  }
}
// Interface plate — actual blower mounting holes intentionally omitted pending physical check.
// Bore diameter is a prototype parameter; use removable clamp/mount with guards and gasket.
module fan_adapter(){
  difference(){
    sq(adapter_side,6);
    translate([0,0,-eps]) cylinder(d=fan_hole,h=6+2*eps);
    small_holes(6);
  }
}
// A corner section to print before any full chamber, checking filter, gasket, M4 and seat.
module hepa_retainer(){ flange_ring(seat_open); }
module fit_coupon(){
  intersection(){
    stage(18,1);
    translate([bore/2-18,bore/2-55,-eps]) cube([40,65,19]);
  }
}
// R0.2 budget option: reuse the existing filter chamber and retainer.
// The extra carbon bed and prefilter can be omitted for clean-flow bench tests.
// Standard 120 mm fan mount fits 25/38 mm frames with 105 mm hole pitch.
// Test actual mounting, opening, gasket and screw length before assembly.
axial_hole=114;
axial_pitch=105;
axial_plate=140;
budget_inlet_h=72;
budget_mouth_x=136;
budget_mouth_y=76;
module rect_profile(w,l,h,z=0){
  translate([0,0,z]) linear_extrude(height=h) square([w,l],center=true);
}
module axial_holes(h,z=0){
  for(x=[-axial_pitch/2,axial_pitch/2],y=[-axial_pitch/2,axial_pitch/2])
    translate([x,y,z-eps]) cylinder(d=bolt_d,h=h+2*eps);
}
// Direct capture mouth for low-resistance testing with no hose.
// Printed part is not a heat-resistant nozzle: keep it away from hot tip/air;
// use a metal capture extension when positioned near hot-air rework.
module budget_inlet(){
  difference(){
    union(){
      profile(flange,corner_clip,flange_t);
      hull(){
        sq(body,eps,flange_t-eps);
        rect_profile(budget_mouth_x+8,budget_mouth_y+8,eps,budget_inlet_h-eps);
      }
    }
    hull(){
      sq(bore,eps,-eps);
      rect_profile(budget_mouth_x,budget_mouth_y,eps,budget_inlet_h+eps);
    }
    holes(flange_t);
  }
}
// Single print combines outlet taper and axial adapter, reducing joints.
module budget_outlet(){
  top=outlet_h-flange_t;
  difference(){
    union(){
      profile(flange,corner_clip,flange_t);
      hull(){sq(body,eps,flange_t-eps);sq(axial_plate,eps,top);}
      sq(axial_plate,flange_t,top);
    }
    hull(){sq(bore,eps,-eps);translate([0,0,top])cylinder(d=axial_hole,h=eps);}
    translate([0,0,top-eps])cylinder(d=axial_hole,h=flange_t+2*eps);
    holes(flange_t);
    axial_holes(flange_t,top);
  }
}
// Printed exhaust-side test grille with integral stand-off.
// Verify clearance and actual finger access; not a certified guard.
// Mount with correctly sized through-bolts, washers and nuts.
module budget_guard(){
  guard_h=15;
  rib_h=3;
  difference(){
    sq(120,guard_h);
    translate([0,0,rib_h])cylinder(d=114,h=guard_h-rib_h+eps);
    for(y=[-56:8:56]) intersection(){
      translate([0,0,-eps])cylinder(d=114,h=rib_h+2*eps);
      translate([-58,y-2.8,-eps])cube([116,5.6,rib_h+2*eps]);
    }
    axial_holes(guard_h);
  }
}
module budget_assembly(){
  color("#7594a6") translate([0,0,192]) budget_inlet();
  color("#6e7c84") translate([0,0,176]) hepa_retainer();
  color("#689caa") translate([0,0,96]) stage(hepa_h,1);
  color("#eee9db",.8) translate([-filter_w/2,-filter_w/2,103]) cube([filter_w,filter_w,filter_h]);
  color("#7594a6") translate([0,0,80]) rotate([180,0,0]) budget_outlet();
  // Fan reference envelope; actual part not modeled here.
  color("#333333",.6) translate([-60,-60,-40]) cube([120,120,38]);
  color("#6e7c84") translate([0,0,-60]) budget_guard();
}
module assembly(){
  // Exploded concept, air from top to bottom. Cartridge and media are reference solids.
  color("#7594a6") translate([0,0,350]) inlet();
  color("#6e7c84") translate([0,0,332]) support_grid();
  color("#a4a8a0") translate([0,0,304]) stage(pre_h);
  color("#6e7c84") translate([0,0,286]) support_grid();
  color("#504c4d") translate([0,0,230]) stage(carbon_h);
  color("#6e7c84") translate([0,0,212]) support_grid();
  color("#6e7c84") translate([0,0,194]) hepa_retainer();
  color("#689caa") translate([0,0,112]) stage(hepa_h,1);
  color("#eee9db",.8) translate([-filter_w/2,-filter_w/2,119]) cube([filter_w,filter_w,filter_h]);
  color("#7594a6") translate([0,0,96]) rotate([180,0,0]) outlet();
  color("#6e7c84") translate([0,0,8]) fan_adapter();
}

if(part=="inlet") inlet();
else if(part=="prefilter_chamber") stage(pre_h);
else if(part=="support_grid") support_grid();
else if(part=="carbon_chamber") stage(carbon_h);
else if(part=="hepa_chamber") stage(hepa_h,1);
else if(part=="outlet") outlet();
else if(part=="hepa_retainer") hepa_retainer();
else if(part=="fan_adapter") fan_adapter();
else if(part=="fit_coupon") fit_coupon();
else if(part=="assembly") assembly();
else if(part=="budget_inlet") budget_inlet();
else if(part=="budget_outlet") budget_outlet();
else if(part=="budget_guard") budget_guard();
else if(part=="budget_assembly") budget_assembly();
else assert(false,str("Unknown part: ",part));
