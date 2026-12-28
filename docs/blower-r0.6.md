# R0.6 — modular blower and instrumentation

R0.5 filter housing and its 63 mm hose interfaces remain unchanged. The fan
is downstream, outside the cartridge housing. Swap the complete fan module
without reprinting the filter shell. This is a geometry and clean-air test
prototype, not a validated protective device.

## Candidate choice

| Exact fan | Supply | Nominal current / power | Max free air | Shutoff pressure | Noise at rated free air |
|---|---:|---:|---:|---:|---:|
| Delta BFB1012VH-AF00 | 12 V | 1.50 A / 18 W | 64.5 m³/h | 486 Pa | 60 dBA |
| Delta BFB1224GH-AF00 | 24 V | 1.60 A / 38.4 W | 102.6 m³/h | 1020 Pa | 65 dBA |

**Preferred first candidate: 24 V**, because the clean-air pressure reserve
is larger; neither fan has demonstrated the required operating point.
A 12 V blower is not intrinsically inadequate, but a small axial PC fan
usually has little pressure reserve for a restrictive cartridge and hose.
The 24 V candidate is louder in the published free-air test. Do not equate
voltage or endpoint ratings with capture, or assume endpoint ratings coexist.

Price planning only: allow roughly EUR 30–45 for a documented 12 V candidate,
EUR 40–55 for 24 V. Check exact suffix, consumer shipping, stock, VAT and
total cost. Distributor availability/prices are uncertain; Mouser listings
may exclude consumers. Unverified low-cost 9733 blowers are not drop-in
performance equivalents. If a local used industrial blower has an identifiable
rating and curve, measure and create another profile.

Sources:
- 12 V [Delta exact datasheet](https://www.delta-fan.com/Download/Spec/BFB1012VH-AF00.pdf), printed page 6 drawing, [DigiKey](https://www.digikey.de/de/products/detail/delta-electronics/BFB1012VH-AF00/2560696).
- 24 V [Delta exact datasheet](https://www.delta-fan.com/Download/Spec/BFB1224GH-AF00.pdf), printed page 5 drawing, [DigiKey](https://www.digikey.de/de/products/detail/delta-electronics/BFB1224GH-AF00/2560699).
- 24 V [Delta product page](https://www.delta-fan.com/BFB1224GH-AF00.html).
  Manufacturer product summary and drawing differ in one overall dimension:
  use the exact drawing (120 × 120 × 32), verify purchased part.
- [HSE solder fume extraction](https://www.hse.gov.uk/asthma/solderers.htm).

## Mechanical interfaces

Coordinates in mm, viewing inlet face as in drawing, center at (0,0), outlet
left, y up. Fan-specific geometry; no copied fan mesh.

| Profile | Fan envelope | Reference inlet diam. | Selected mounting centers | Outlet outer, nominal |
|---|---|---:|---|---|
| delta12 | 97.2 × 94.4 × 33 | 58.9 | (+39,+39), (-32,-32) | 33 × 57.9 |
| delta24 | 120 × 120 × 32 | 76 | (+52.5,+57.5), (-52.5,-47.5) | 32 × 60 |

The 24 V drawing shows nine holes; two diagonal corners are used here.
Check the inlet face orientation and definition of inlet diameter on actual
parts; nominal gasket lands, bolt grip lengths, outlet accessible straight
lip length and inside outlet height remain unmeasured.

Parts for each profile:
- inlet adapter (matching diagonal bolt pattern, nominal 1 mm diameter
  clearance vs drawing aperture, transition to 63 OD/56 ID).
- outlet adapter (rectangular slip socket to circular 63 OD/56 ID), provisional
  4 mm insertion and 0.8 mm total width/height clearance. **No self-retaining
  snap/clamp**: verify socket, gasket, and design positive retention and
  independent hose support before operating.
- inlet and outlet fit coupons, print these before full adapters.
- two identical 20 mm standoff feet, with through-fastener/nut tool access.
  Clamp mounting ears only with washers and compatible M4 fasteners, not the
  impeller or thin shell. Keep existing openings clear; check screw heads,
  cables, rear clearance, rigidity. Feet screw to a work base.
- optional 63 mm inline pressure spool, two identical copies for dirty and
  clean sides. M5 pilot 4.2 mm and flush 2.5 mm pressure tap; hand tap and
  seal a suitable fitting after measuring. Do not print a fragile hose barb.
  Keep fitting out of the airflow path; plug airtight if not used. No pressure
  rating. Spools approximate filter-module pressure drop, including adapters.
  Use suitable hose and clamps; each added connection is a potential leak.

The outlet transition is a simplified loft; the actual nozzle rim, attachment
points, gasket and mount are not physically verified. Never power a blower
with exposed rotating parts. Install appropriate mechanically secure intake
and exhaust guards or secure duct connections that prevent access.

## Electrical plan / mechanical gate

See [low-voltage test wiring](../electronics/blower-r0.6.md). No PCB yet.
Use the external 12 V or 24 V regulated supply appropriate to the exact fan;
avoid interchangeable unkeyed connectors that can apply 24 V to a 12 V fan.
A three-wire AF00 tachometer is not a PWM command line. Characterize at full
nominal voltage first. A regulated adjustable DC supply is suitable for
controlled bench tests within the specified range; qualify minimum usable
flow and reliable startup separately rather than assume a voltage is safe.

Order/measure exact fan, print coupons, confirm the rim and bolt patterns.
Design final outlet mechanical retention, choose gasket/fasteners, secure
guard and validate duct connections. Then record clean-air pressure drop and
actual flow (short and long hose, different cartridges, clean and loaded).
Observe source capture with safe tracer, appropriate ventilation and qualified
assessment. A differential pressure sensor alone does not measure source
capture or carbon saturation. Prefer safe outdoor exhaust. Not for welding,
grinding, sparks, solvents or combustion. No protective claims.

## Rebuild

    python mechanics/build123d/blower_r06.py --output build/blower-r06

    blender -b --python mechanics/build123d/make_blender_r06.py -- build/blower-r06/delta24

build123d 0.10.0 / Blender 4.3.2. Both profile kits passed single-solid, closed oriented STL edges, conservative P1S part-envelope and unobstructed central passage checks. Shared foot and tap spool STL hashes match between variants. Both native Blender layouts reopened with five separate objects. Export individual STEP/STL and a separated parts layout
GLB/STEP. The kit is not a fully mated fan assembly; the purchased fan is
not modeled. Physical fit, duct retention, slicing, noise, airflow and
electrical tests remain pending.
