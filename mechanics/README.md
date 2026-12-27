# Mechanics R0.1

The enclosure is a bolted stack of separately printable modules, not a glued box.
Nominal flange footprint 238 × 238 mm with clipped corners. This fits the printer's
nominal 256 × 256 bed, but Bambu Studio's exclusion zones, brim and actual bed
position must be checked before printing. Height of each printed part < 100 mm.

## Parts
- inlet: tapered 63 mm nominal hose adapter (56 mm bore) with clamp bead. A heat-resistant metal hood
  at the soldering station is purchased, not printed. Hose must be compatible with
  inlet OD (63 mm), adapt OD once hose is selected.
- prefilter chamber: 12 mm deep; 10 mm nominal pad. Two support grids retain pad.
- carbon chamber: 40 mm nominal shell height; two support grids sandwich stainless
  mesh. Fill to the actual packed bed depth without voids; ~0.6–0.9 kg for ~30–40 mm
  full bed, based on 530 kg/m³ bulk density and 208.5 mm square face.
- HEPA chamber: 66 mm height, 208.5 mm cavity, 193 mm seat aperture; 5 mm seat and
  57 mm published cartridge leave 4 mm for the two compressed gasket faces.
  Confirm real cartridge profile, edge width, tabs and direction with calipers.
  Upper compression: use an annular 3 mm closed-cell gasket on top of cartridge
  and a matching ring at lower seat; separate HEPA retaining ring presses the top gasket.
  Adjust spacer or seat opening when measured. Never compress filter pleats.
- HEPA retainer: removable ring with 193 mm nominal opening; distributes compression across the cartridge frame, confirm actual lip width.
- outlet: clean-air plenum transitioning to a 140 mm adapter flange.
- fan adapter: generic 140 × 140 × 6 mm plate with 80 mm provisional intake and four
  common M4 interface holes. **Not a final Delta mounting plate**. Actual intake,
  offset, holes, gasket and mount are pending measured/datasheet dimensions.
- fit coupon: cropped corner of chamber for fit clearance and gasket seat. Print
  this first; test with real purchased filter. No need to print all before fit check.

## Assembly (concept)
From hood side: inlet → support grid → prefilter chamber + pad → support grid →
carbon chamber + upper/lower stainless retention meshes (mechanically clamped) →
support grid → HEPA retainer → HEPA cartridge chamber → outlet → fan adapter → blower on clean side.
The support grid between prefilter and carbon can also retain carbon mesh; mesh
must overlap and remain securely clamped. Every interface gets continuous closed-cell
gasket tape on the annulus, outside flow opening and inside screw pattern.
Use removable M4 machine screws (length chosen at each flange joint), washers and
nuts. Do not rely on threads in PETG for repeated servicing. Adjacent flanges may
need longer bolts where a panel is sandwiched; verify nut clearance in CAD/slicer.

Blower inlet must be sealed to adapter with gasket and mechanically restrained;
its side outlet is clean exhaust. Keep intake and discharge separated. Guard
moving parts and provide stable feet/carry handle, strain relief and an exhaust
connection as required; these are not yet modeled. Never locate a printed hood
near the hot-air tip. Do not use the unit for flammable solvents, sparks or hot gas.
Put electronics outside the contaminated air path.

## Print starting points (not yet physically tested)
PETG (or suitable fire/temperature-rated enclosure material where needed), 0.4 mm
nozzle, 0.20 mm layer, >=4 perimeters, 5 top/bottom layers, 20% infill. Check all
walls and seam leakage. Print transition large flange down; some portions may
need support or a revised taper. No safety claims based on material alone.
Export with tools/build.py and inspect the slices visually.
