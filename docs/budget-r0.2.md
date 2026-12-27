# R0.2 — budget prototype proposal (2026-12-27)

Goal: print nearly all mechanics on the P1S and buy the minimum number of
functional/consumable components. Keep the existing 207 × 207 × 57 mm cartridge
and 238 mm flange footprint. R0.1 remains a higher-pressure, modular test option.

## Simplified configuration

Direct capture mouth (test first without hose) → optional thin coarse prefilter →
Schwaiger 658033 combined H13 + activated carbon cartridge → integrated clean-side
outlet transition with standard 120 mm fan mount → guarded outlet.

- The cartridge already contains carbon. Do not buy or install a separate
  pellet bed for initial flow/fit experiments. Retain the old carbon module as
  an option **only if appropriate media, actual gas capture and capacity are
  confirmed**; the built-in carbon amount, capacity, and suitability for
  solder-flux vapours are unknown. Neither configuration is validated for
  recirculation. Safe outdoor exhaust preferred; ventilate the workspace.
- Separate prefilter is optional for initial measurements; a coarse mat may
  prolong cartridge life at the cost of pressure drop. Test with/without.
- Reuse hepa_chamber, hepa_retainer and fit_coupon from R0.1. Leave out the
  carbon chamber and extra grids when not used. Maintain continuous compressed
  seals and verify the filter's direction/seal land. Do not print filter media.
- Print the direct mouth, integrated axial transition, exhaust grille, future
  stand and duct adapters. The mounting geometry has not been physically
  verified. A rigid printed duct/segments with smooth, wide bends are possible;
  start direct to avoid duct resistance. Joints need sealed couplers. Printed
  parts are not appropriate for contact with hot tips, hot rework air or sparks.
  Use a heat-resistant metal capture extension when placing a hood near hot work.
- Use gasket tape and mechanical fasteners, not unverified printed threads or
  FDM-only seals. Mechanical protection and leakage must be tested. No printed
  high-speed impeller, no internal mains, no custom PCB initially.

## Candidate motors: 12 V is not the limiting factor

The two maximum ratings are **different operating points**: free-flow volume
and shutoff static pressure. Actual flow depends on the system pressure curve.
Filter drop is not published by Schwaiger. Measure the combined cartridge,
mouth/duct and real flow with a clean and loaded filter. Until then, no selection
guarantees fume capture. Candidate screening data, prices excluding shipping:

| Candidate | Free-flow (m³/h) | Shutoff (Pa) | Price | Remarks |
|---|---:|---:|---:|---|
| Arctic P12 Pro, 120 × 120 × 25, 12 V 0.33 A | 131 | 68 | €5.90 | inexpensive, documented PWM; only low-resistance test |
| Arctic P12 Max, 120 × 120 × 25, 12 V 0.29 A | 138 | 43 | €6.89 | less pressure than Pro; use if already owned |
| Delta QFR1212EHE, 120 × 120 × 38, 12 V, 1.0 A nominal/1.5 A max for base model | ~292 | 210 | €9.90–13.50 used OEM | preferred budget test candidate; OEM suffix -6H31 or -BD26 may differ; verify label, pinout, actual curve and noise (~59 dBA base model) |
| Delta PFC1212DE-F00, 120 × 38, 12 V 4 A | 425 | 352 | €50.96 new; used OEM PFC1212DE 3.24 A €17.95 | stronger alternative, OEM suffix data and connector not verified; requires adequately rated supply |
| GDSTIME 12032, 12 V, 120 × 120 × 32 radial | ~60 | not verified | €13.89 | price from aggregator; no trustworthy pressure curve found, do not choose on airflow alone |
| Delta BFB1212GH-AF00, 12 V radial, 3.3 A nominal | ~102 | 1,020 | not in stock at distributor | industrial high-pressure reference; ~65 dBA and higher supply budget |

QFR is a practical budget trial, not a validated final fan. The interchangeable
120 mm mount also accepts P12 Pro or PFC if physically verified, and avoids
reprinting the cartridge housing. Do not assume a server fan uses standard
PC PWM wiring: verify exact part and pinout. A documented 4-pin P12 Pro is
easier to control. Two identical fans in series can increase pressure, not
double free airflow; only test with an appropriate spacer/plenum and actual
P/Q measurements. A small 5015 printer blower is not a suitable default for
full-size cartridge source capture.

## Minimal shopping list

| Item | Price including VAT if listed |
|---|---:|
| Schwaiger 658033 H13 + carbon, 207 × 207 × 57 | €15.50 |
| Used QFR1212EHE OEM 120 × 38 | €9.90–13.50 |
| PETG stock (estimate, revise after slicing) | €10–20 |
| Closed-cell gasket tape, M4 screws/washers/nuts (estimate) | €5–10 |
| DC rated switch, fuse/holder, connector and wire (estimate) | €3–7 |
| Existing suitable external 12 V supply | €0 if available |
| Optional new Mean Well GST36E12-P1J 12 V 3 A | €16.90 |
| Optional G2 10 mm prefilter, 500 × 500 | €2.00 |

Initial direct-mouth estimate €43–66 with existing suitable supply; €60–83
with the listed new supply, before shipping, metal heat-resistant extension,
measurement tools or optional duct. No separate carbon purchase, metal grid,
commercial hose, PWM controller or PCB required for initial non-fume flow
testing. Do not cut costs by omitting needed seals, guards or electrical protection.

## Electrical starting point

External regulated, safety-certified 12 V DC adapter → appropriately rated
fuse/holder → DC-rated switch → fan. Use actual OEM label and startup current
to select power supply, fuse, wire and connector; a 3 A adapter is a candidate
for QFR/P12, not for the 3.24–4 A PFC or 3.3 A BFB. Verify polarity/pinout,
insulate unconnected tach/PWM leads, use strain relief. Keep terminals covered.
R0.1 KiCad is a 24 V wiring diagram and is not the R0.2 final schematic.
No speed control until capture is characterized; add verified PWM input only
after choosing fan.

## Printed parts and checks

In mechanics/enclosure.scad: budget_inlet, budget_outlet and budget_guard;
budget_assembly previews how these mate to the previous filter parts. The
budget outlet integrates the fan interface (114 mm opening, 105 mm hole
pitch, 140 mm top flange). Check actual opening/frame before fabrication.
Use correctly sized through-bolts, washers and nuts; confirm blade clearance
and guard access. Fan assembly must be stable and exhaust must not blow smoke
toward the operator. Inspect slicer and filter seal alignment before printing.
Run python tools/build.py --budget. Original parts remain available with
python tools/build.py.

First tests: cartridge fit coupon, fan pinout and current, clean filter pressure
drop, measured volume at hood, capture visualization with a safe tracer
(no deliberately generated hazardous fumes), leak/bypass and loaded-filter
performance. For hot-air work use heat-resistant metal capture at work point.
Actual protective performance and gas breakthrough require appropriate validated
testing; airflow alone or absence of odour is not proof of safe air.

## Sources / price leads

- Filter: https://schwaiger.de/products/hepa-h13-aktivkohlefilter-1
- Filter sheet: https://download.schwaiger.de/datasheets/658033_4004005658033.pdf
- P12 Pro: https://www.arctic.de/en/P12-Pro/ACFAN00305A
- P12 Pro price: https://www.alternate.de/ARCTIC/P12-Pro-Geh%C3%A4usel%C3%BCfter/html/product/100140618
- P12 Max: https://geizhals.de/arctic-p12-max-schwarz-acfan00280a-a2902291.html
- QFR base model: https://www.digikey.de/de/products/detail/delta-electronics/QFR1212EHE/5799878
- QFR used €9.90: https://www.ebay.de/itm/167257053085
- QFR refurbished €13.50: https://www.alles4pc.de/produkt/computer-komponenten/cpu-kuehler-und-zubahoer/kuehler-und-luefter/120mm-luefter/delta-12v-luefter-fan-qfr1212ehe-6h31-qfr1212ehe-120-x120x38mm-a3c40089133-l23/
- PFC reference: https://www.digikey.de/de/products/detail/delta-electronics/PFC1212DE-F00/1850533
- PFC used OEM: https://www.ebay.de/itm/177375215862
- GDSTIME price aggregator: https://www.moebel-und-garten.de/Living/Schoener-Wohnen/120mm-Geblaese-Luefter-120-x-32mm-12V-Turbinen-Turbo-120mm-Radialventilator-12CM-Kuehlung-Ventilator-3000-U%2Cmin-12032-Radial-Luefter-fuer-Kuehlschrank-Inflatables-BBQ-3912471649
- BFB 12 V: https://www.digikey.de/de/products/detail/delta-electronics/BFB1212GH-AF00/2560507
- 12 V supply: https://www.berrybase.de/meanwell-schaltnetzteil-12v-dc-3-0a-mit-hohlstecker-5-5x2-1mm
- Prefilter: https://www.as-luftfilter.de/filtermatten-zuschnitte-g2-m5/filtermatten-zuschnitte-g2/filtermatten-zuschnitt-gueteklasse-g2-abm-500-x-500-mm.html
- HSE source capture: https://www.hse.gov.uk/asthma/solderers.htm
- RPI soldering guidance: https://ehs.rpi.edu/lab-research-shop-safety/soldering-safety-guidelines

Prices observed in web search results on 2026-12-27; check availability,
condition, shipping, taxes and exact SKU before buying.
