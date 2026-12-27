# R0.4 — compact cylindrical cartridge test module (2026-12-28)

Status: **CAD prototype, not a validated protective device; not fabrication-ready**.
The user selected a small cylindrical HEPA/carbon cartridge. R0.3 remains available.
We will first characterize clean-air flow on an interchangeable module, not lock an
untested blower into a one-piece housing.

## BOM candidates

| Component | Candidate / dimension | Planning price | Decision |
|---|---|---:|---|
| Filter | vhbw replacement for CONOPU DH-JH01/DH-JH06, listing EAN 4069099829578 (2 pack); OD 131, ID 85, H 93 mm | €20–26 / 2 | Target envelope; vendor H13 claim only; buy/measure exact SKU |
| Fan B1 | Delta BFB1012VH-AF00, 12 V, 1.5 A nominal, 18 W, 97.2 × 94.4 × 33 mm, 3-wire tach | ~€30 incl. VAT as observed in distributor listing, verify live price/stock | First documented lower-cost test candidate, not final |
| Fan B2 | Delta BFB1224GH-AF00, 24 V, 1.6 A, 38.4 W | ~€44 as previously documented | Existing higher-pressure alternative, interchangeable via hose |
| Power | External certified 12 V DC ≥3 A supply, if B1; matched rated plug/jack | €10–20 estimate | Check exact adapter, startup and ratings; 24 V only for B2 |
| Housing | PETG, two printed solids; supports likely on side port and cap locator | €5–10 material estimate | No print yet |
| Seal | Cut impermeable closed-cell silicone/EPDM gasket sheet; two filter rings and one housing ring | €3–8 estimate | Confirm compression and actual seal lands |
| Fasteners | 6 M4 bolts/nuts/washers; length TBD from gasket compression | €2–4 estimate | No printed air-seal threads |
| Capture | 63 mm nominal-ID hose; metal capture hood; clamps | €15–25 estimate | Verify actual hose and heat resistance |
| Wiring | DC-rated fuse, switch, connectors and enclosed strain relief | €5–10 estimate | Confirm actual fan startup; no internal mains |

Rough total with B1 (including two filters): €90–135 plus shipping and measurement
equipment. This is a conservative planning estimate, not a quote. If the owner
already has a suitable certified power adapter and hose, reuse them. Do not select
an undocumented cheap 5015/7530 blower merely because its free airflow seems high.

## Why the cylinder

OD 131 × H 93 gives an outer gross mantle area π × 131 × 93 ≈ 383 cm², vs
428 cm² gross frontal area for the original 207 × 207 mm flat cartridge.
The cylinder footprint is ~135 cm². These figures are NOT actual pleated media
area or evidence of equivalent pressure loss, gas capacity or durability.
A supplier claims H13 plus activated carbon; independent EN 1822 test evidence
and performance for soldering flux vapours remain unknown.

## Mechanics

Air path: heat-resistant metal capture hood -> short hose -> Ø63 side spigot ->
dirty annulus -> filter (outside to inside; confirm direction) -> clean center ->
sealed cap -> Ø63 hose interface -> separate centrifugal blower -> safely routed
outdoor exhaust. Do not allow direct contaminated-air bypass into the center.

The two CAD solids form a cartridge module only. The blower housing/mount, guard,
hose-to-blower transition, complete extraction arm and electrical enclosure are
still to be designed from purchased hardware. A detachable clean cap allows future
integrated blower modules without reprinting the entire dirty chamber.

- Nominal chamber 160 mm OD, 153 mm ID, 100 mm high; radial nominal clearance 11 mm.
- Flange OD 184 mm, six M4 holes at PCD 170. Bolts/nuts clamp the lid and seals.
- Both hose spigots are nominal 63 mm OD / 56 mm ID; fit and retained length TBD.
- Lower solid floor closes the core; annular 133 mm-ID locating rims position the
  filter ends, assuming rigid rims exist there. The lower and upper filter seals
  must seal separately from the housing seal. No glue required; replace all seals
  if damaged. Locator clearance is a nominal assumption.
- Filter gaskets provisional OD 129 / ID 87 / compressed 2 mm. Housing gasket
  provisional OD 163 / ID 153 / compressed 2 mm. Select stock and compression
  only after measuring the end faces. Never clamp pleats as the sealing surface.
- Assembly service axis is +Z (remove fasteners, lift cap, pull cartridge).
- Printed parts fit nominal P1S envelope; supports/bridging/orientation and air
  leakage must be reviewed in the slicer. Do not print full parts before a
  gasket-seat test coupon and physical measurement.

## Blower engineering

Delta's BFB1012VH-AF00 datasheet specifies 1.075 m³/min = 64.5 m³/h at zero static
pressure and 49.58 mmH2O ≈ 486 Pa at zero airflow, 4500 RPM and 60 dBA nominal.
These are different endpoints, not simultaneous performance. The manufacturer
also specifies a 7.0–13.2 V operating voltage; this does NOT establish an
acceptable lowered-voltage capture setting. Do not PWM-chop the supply or apply
PWM to the AF00 tach wire. Use full nominal 12 V for bench characterization.
Verify exact label, pinout and startup (label current can differ from rating).
If measured capture is inadequate, use the larger 24 V blower or redesign the
filter/duct restrictions; do not rely on the smaller candidate because it fits.

Measure differential pressure across the clean cartridge at flows spanning the
achievable range, e.g. 20/30/40/50 m³/h if attainable, with an appropriate duct
method. The 56 mm ID bore corresponds geometrically to mean velocities
of 2.26/3.38/4.51/5.64 m/s respectively. These are duct velocities, NOT capture
velocities at the solder joint or safety acceptance thresholds. Compare blower
curve to measured system resistance; include hose, hood, adapter, exhaust and
loaded-filter conditions. Confirm actual capture at the source with safe tracer
visualization and qualified exposure assessment. Avoid intentionally generating
harmful fumes for initial tests.

## Electrical test design

External certified DC adapter -> keyed DC jack -> rated DC fuse/holder ->
DC-rated mechanical on/off switch -> fan positive. Return directly to supply
negative. Insulate unused tach wire. Verify manufacturer pinout and measured
startup to select fuse, wiring, connector and switch ratings; >=3 A at 12 V for
connector/switch is a provisional minimum, not a completed wiring approval.
Protect fan openings and terminals. No mains in printed enclosure, no PCB yet.
Speed control and pressure/airflow monitoring are later options, not substitutes
for effective extraction or gas breakthrough assessment.

## Gate before committing to a build

1. Measure filter OD/ID across rims, height including existing foam, rigid seal
   land width, direction, and variation between cartridges; revise model.
2. Select blower exact SKU, obtain drawing and verify its intake side, mounting
   holes, outlet, cable clearance and guard. Design and test removable adapter.
3. Print a small fit/seal coupon and inspect the actual gasket compression.
4. Slicer check, chamber leak/bypass test and clean-air pressure/flow tests.
5. Verify source capture and safe exhaust; do not claim recirculated air safe
   based on H13 marking, odor, tach or visible smoke. Carbon capacity and
   breakthrough for the actual flux need evidence. Use ventilation and avoid
   exposure. Not for welding, grinding, solvents, sparks or combustion fumes.

## Links / evidence

- Filter supplier listing: https://www.manomano.de/p/vhbw-2x-hepa-filter-h13-kompatibel-mit-conopu-dh-jh01-dh-jh06-luftreiniger-ersatz-filter-mit-integriertem-aktivkohle-filter-86433182
- Blower manufacturer PDF: https://www.delta-fan.com/Download/Spec/BFB1012VH-AF00.pdf
- B1 price lead: https://www.digikey.de/de/products/detail/delta-electronics/BFB1012VH-AF00/2560696
- Higher-pressure alternative: [R0.1 BOM](bom.md)
- HSE source extraction: https://www.hse.gov.uk/asthma/solderers.htm
- HSE LEV guide: https://books.hse.gov.uk/gempdf/hsg258.pdf
- MIT EHS: https://ehs.mit.edu/wp-content/uploads/EHS-0167.pdf

## Rebuild

With Python 3.12 and the existing pinned build123d requirements:
```sh
python -m pip install -r mechanics/build123d/requirements.txt
python mechanics/build123d/cylindrical_r04.py --output build/cylindrical-r04
blender -b --python mechanics/build123d/make_blender_r04.py -- build/cylindrical-r04
```
See [R0.4 prototype exports](../prototype/r0.4/README.md).
