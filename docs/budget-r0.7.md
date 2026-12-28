# R0.7 — low-cost first prototype

User decision: one fixed DH-JH01/DH-JH06-compatible combined filter
([Amazon ASIN B0F7LJ7K46](https://www.amazon.de/dp/B0F7LJ7K46)), one inexpensive
DC blower, no adjustable arm, PCB, pressure sensor, or optional additional
carbon bed in the first clean-air prototype. Keep earlier R0.5/R0.6 variants
for later experimentation.

## Purchase list (28 December 2026)

| Part | Choice | Planning cost |
|---|---|---:|
| Filter | User-selected Amazon ASIN B0F7LJ7K46; exact page not accessible in research | use actual checkout price; example EUR 10–15 per cartridge, unverified |
| Blower | M-FAN DB12032B24HA, 24 V, 1 A nominal | EUR 13.52 including 19% VAT, before shipping |
| Supply | reuse compatible certified 24 V adapter rated at least 2 A; otherwise Mean Well GST60A24-P1J 24 V/2.5 A | EUR 0 existing / 17.80 price lead |
| Hose | existing suction hose measured at end; otherwise 50 mm ID vacuum hose, 1m | EUR 0 / 10.27 price lead |
| Cheaper hose option | 38 mm ID pool vacuum hose with end cuffs, 1m | EUR 2.45–2.61 price leads (shipping may dominate) |
| Printed parts | PETG, chamber, cap and two nozzles; 100% CAD solid volume upper estimate 0.84 kg, ~EUR 17 at EUR 20/kg before support/waste | slicer estimate pending |
| Fasteners/sealing | six M4 bolts/nuts/washers, three blower M4 bolts with large washers/nuts, clamps, closed-cell gasket material, DC switch/fuse/jack/insulation | EUR 5–12 planning, reuse available stock |

Indicative total with existing supply/hose, assuming filter EUR 10–15,
includes solid-volume filament estimate and basic hardware: EUR 45–58;
with new 24 V supply and 38 mm hose: EUR 65–78. Actual slicer material
may be lower, shipping extra. Safe outdoor exhaust duct, suitable heat-resistant
hood/end guard and test equipment are additional if not already owned.
No exact Amazon checkout price was available. These are parts estimates,
not a validated personal exposure protection system.

Sources:
- [M-FAN seller](https://www.meintechnikshop.com/120x32mm-Radialluefter-M-FAN-DC-24V-DB12032B24HA/DB12032B24HA), EUR 11.36 net before shipping, and [manufacturer family drawing and curve](https://www.meintechnikshop.com/media/pdf/DB12032.pdf).
- [Mean Well 24V 2.5A supply](https://www.reichelt.de/de/de/shop/produkt/tischnetzteil_60_w_24_v_2_5_a-171056).
- [50mm ID vacuum hose](https://auwatec.de/produkte/staubsaugerschlauch-dn-50-mm-schwarz-meterware), 10.27 incl VAT/m.
- [38mm meterware pool hose](https://www.shop28.de/poolzubehoer/installation-poolschlauch/poolschlauch-32-mm-38-mm/poolschlauch-blau-schwarz-nw-38/poolschlauch-blau-nw-38-mm-1-lfm?c=62) and [alternative](https://www.schwimmbadshop.com/becken-reinigungs-geraete/schwimmschlauch/).
- [same appliance family reference vhbw filter](https://www.saturn.de/de/product/_vhbw-55116-hepa-filter-159997945.html); this is NOT proof of the exact selected ASIN geometry.

## Why this fan

The DB12032B24HA is inexpensive and available in the seller listing.
The family datasheet 24H ratings are 24 V, 1 A, 24 W, 3500 rpm, 64.8 m³/h
free flow, 354 Pa shutoff, 56.1 dBA. The seller's other flow and pressure
fields are internally inconsistent; use the family curve as provisional,
verify the label/revision and measure. The published curve falls with increasing flow. It is considerably
weaker than the Delta R0.6 candidate but much cheaper. No guarantee that
it will deliver enough against this filter/hose.
12 V alternative if a suitable supply is already owned:
[M-FAN DB09733B12HA](https://www.meintechnikshop.com/97x33mm-Radialluefter-DC-12V-DB09733B12HA/DB09733B12HA)
EUR 12.42 net (~14.78 gross); family [drawing & curve](https://www.meintechnikshop.com/media/pdf/DB09733.pdf)
12H row 1 A / 12 W, 1.01 m³/min free, 330 Pa shutoff, seller 286 Pa.
Different mounting pattern; not supported by this direct lid yet. The 24 V
choice is cheaper at observed prices and has a larger housing.

## Mechanical layout

Air path: interchangeable hood -> short hose or offcut sleeve ->
single sealed chamber -> filter outside-in -> center -> integrated cap ->
downstream blower -> securely fitted guarded exhaust, preferably routed outdoors.
Only two structural printed components: sealed filter chamber and removable
direct-fan cap. The reference assembled module is 198.5 × 184 × 161 mm
including the blower bounding envelope/side port, excluding hose/nozzle.
Chamber bottom and ring seal close the core; cap and housing seals are
separate. Six M4 through-bolts fasten chamber/cap. Separate upper fan gasket
and three M4 bolts with large washers/nuts attach blower to pad on cap.
The placeholder fan envelope is deliberately not the real mechanical shape.

Speculative filter nominal dimensions OD 131, bore 85, height 93 mm (same appliance family
as R0.4). **Exact ASIN dimensions and rim geometry have not been verified.**
User must measure actual outer/inner diameters, height, rigid upper/lower seal
land and direction before final printing. Seal rings provisional 129/87 mm
OD/ID at 2 mm compressed thickness; housing gasket on flange, separate
fan gasket nominal 96/76 mm. Use impermeable compressible gasket stock, not
rigid printed rings. Rebuild with measured filter JSON:
`{"od":131,"id":85,"h":93,"seal_od":129,"seal_id":87}` (illustration only).
The cap assumes both cartridge faces have the same valid circular seal land.

Fan data family drawing: 120 × 120 × 32; 74.5 mm inlet reference, three
4.5 mm mounting holes; exact
center reference to the mounting holes not dimensioned in drawing. Provisional
mounting coordinates relative to intake center (-52.5,-47.8),
(+52.5,-47.8), (+52.5,+57.5) mm. Printed 7 mm clearance holes
need large washers. Print included fan-face coupon first, measure and adjust
FAN_MOUNTS (also check mounting face, inlet and gasket sealing land).
Print exhaust lip coupon to check outlet fit (nominal 32 × 61.4 outer,
28 × 56.7 inner; assumed 4 mm insertion). Optional printed exhaust adapter
is not self-retaining: design positive retention and secure duct support
after measuring actual lip. Guard rotating parts and mount/anchor base so
hose forces cannot tip the unit. Do not run with an unsecured nozzle/exhaust.

## Two interchangeable nozzle patterns

| | Wide hood | Focused hood |
|---|---:|---:|
| Clear mouth | 140 × 75 mm | 55 × 35 mm |
| Geometric area | 105 cm² | 19.25 cm² |
| Illustrative face velocity at 30 m³/h | 0.79 m/s | 4.33 m/s |

Example velocities are ideal area averages **at the mouth**, not a measured
flow or capture velocity at the joint. The wide hood does not automatically
capture from a large distance; use directly adjacent to work and confirm
capture. The focused hood allows more concentrated airflow close to a specific
solder joint, at the same actual flow; nozzle losses differ.
Both have identical male hose connection. Fit hose to chamber and nozzle using
appropriate clamps; optionally use a very short offcut of the same hose as a
sleeve to attach the broad mouth directly to the filter body, no separate
articulated arm. Support a hose independently. Printed hoods are cold-air
geometry prototypes; use a heat-appropriate metal mouth/end near the soldering
tool; keep PETG/PE hose away from iron, hot air jet and hot work.
Use 50 mm hose ID if possible; 38 mm is cheap for short targeted suction but
has more pressure loss. The bores in the print are nominal ID 44 and 32 mm,
respectively. Existing 32/35/38/50 mm hose can be accommodated by rebuilding
with its measured end inside diameter. Do not confuse hose ID and OD.

## Minimal electrical circuit

External certified 24 V adapter -> rated DC connector -> DC fuse -> DC on/off
switch -> red fan lead; black lead -> return (check model label and polarity).
No mains in print. The exact SKU's datasheet nominal 1 A; verify startup current,
temperature, and measured wiring/connector/switch/fuse ratings before operation.
Use short 0.5–0.75 mm² wire, proper strain relief, and insulated terminals.
No speed control initially; if fan has extra leads, insulate separately until
manufacturer pinout verified. Reuse an existing certified 24 V supply only
if compatible voltage/current/polarity.

## Generate / validate

    python mechanics/build123d/budget_r07.py --hose-od 50 --output build/budget-r07-50
    python mechanics/build123d/budget_r07.py --hose-od 38 --output build/budget-r07-38
    blender -b --python mechanics/build123d/make_blender_r07.py -- build/budget-r07-50

Use `--filter-json path.json` with actual measured geometry. Build123d 0.10.0,
Blender 4.3.2. Both sets digitally checked for valid single solids, oriented
closed STL edges, part envelope, clear axial passages and positive volume
intersections in assembled and exploded static poses. Native 50 mm Blender
animation reopened with eight moving/static assembly elements plus two separate
nozzles. Not a real-time motion collision simulation. No physical fit, slicer,
actual pressure/flow, noise, sealing, safe capture, or gas removal test.

Before practical use: verify coupons/filter fit, print and leak/bypass test,
measure real flow with filter/hood/restrictions, assess actual capture with
safe tracer and appropriate ventilation, preferably safely route exhaust
outdoors. HEPA does not remove gas vapors and a small integrated carbon layer
does not establish safe recirculation. See [HSE solder fume](https://www.hse.gov.uk/asthma/solderers.htm).
Do not use for welding, cutting, grinding, solvents, sparks or combustion.
