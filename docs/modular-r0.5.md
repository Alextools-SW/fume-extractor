# R0.5 — interchangeable radial filter module

## Decision

Use a common cylindrical dirty-side chamber and a removable sealed top cap.
A cartridge is held between a closed lower pedestal and an upper reducer to
the clean-side opening. Both orange printed adapters and the two filter-facing
gaskets are cartridge-specific; the chamber, cap, side spigot and blower-side
hose are independent of the cartridge in a given shell family. Air travels
outside-in through a compatible radial cartridge, then upward through its
central bore. The lower adapter closes the axial bypass path.

A different-sized cartridge must not be forced into the common body. A larger
or taller body can be regenerated; the lid changes with diameter but retains
the clean interface, and the side spigot is identical. A shorter body gives up
some of the future height compatibility. No snap hooks specific to a filter
manufacturer are required.

## Profiles (mm)

| Profile | OD | Bore ID | Height | Status |
| --- | ---: | ---: | ---: | --- |
| vhbw CONOPU-compatible | 131 | 85 | 93 | Published nominal dimensions from R0.4; actual seal lands pending |
| vhbw Airtok AP0601-compatible | 141 | 91 | 155 | Published nominal dimensions; actual seal lands pending; geometry test, not a buying recommendation |
| Trotec AirgoClean 11 E, 7160000511 | unknown | unknown | unknown | Pending physical dimensions and seal geometry |

Airtok reference: [Kaufland listing](https://www.kaufland.de/product/529925067/)
(supplier claims H13 + activated carbon; €19.99 at research time).
Trotec reference: [original replacement filter](https://de.trotec.com/shop/hepa-filter-fuer-airgoclean-11-e.html)
(€5.99 promotional listing at research time; price/stock may change). No Trotec
dimensions were confirmed. Neither a filter class nor the presence of carbon
validates gas removal or leakage in this prototype.

Shared body: 178 mm inside, 186 mm outside, 214 mm lid flange, 200 mm chamber
height. For this body, nominal compatible maximum OD 158 mm and height 157 mm
(subject also to inner bore, seal lands, adapter geometry and real airflow).
A 20 mm diametral dirty-side clearance is reserved. The compact vhbw body
retains the 178 mm diameter but reduces chamber height to 138 mm.
Assembled module incl. side spigot, excluding blower/hoses:
236.9 × 214 × 249.9 mm (shared) or 236.9 × 214 × 187.9 mm (compact).
All individual modeled print parts fit a conservative 250 mm bounding box
for the P1S; slicing, printing and fit are not yet tested.

## Interface and hardware

- Six M4 clearance holes on the cap flange; use through bolts, washers and nuts.
- Detachable side plate: 84 × 84 mm, 68 mm square M4 pattern, provisional
  blind insert pockets (5.2 mm diameter x 8 mm deep); select inserts before print.
- Both hose spigots: 63 mm OD, 56 mm clear ID. Measure hose before selecting clamps.
- Five gasket interfaces: lower cartridge rim, upper cartridge rim, cap/reducer,
  chamber/cap, side plate/chamber. Models show nominal 2 mm compressed thickness,
  not printable rigid seals. Use suitable compressible closed-cell stock and check
  compression/air tightness, including the actual cartridge rim.
- Print parts in PETG for trials (not heat resistant, fireproof or necessarily
  airtight). Keep hot tools, sparks and combustion away; use a heat-appropriate
  nonprinted capture hood near soldering. Guard the blower and keep mains external.
- Cartridge may already combine particle and carbon media. Do not duplicate
  carbon bed by default for fit trials; use a replaceable coarse prefilter if
  practical and leave the blower external so an additional gas stage can be tested.
  A thin carbon layer may have limited capacity. Prefer safe outdoor exhaust,
  not recirculation as a presumed safe alternative.

## Trotec onboarding

Measure with calipers: widest outer diameter (including ribs), minimum open
central bore, overall height (including end foam), top and bottom rigid sealing
land inner/outer diameters, which end(s) are open, and actual airflow direction.
The current adapter assumes a common circular seal land on both ends and radial
outside-in flow. If the faces differ or the bore is offset, revise the adapters
rather than inventing dimensions. Complete the JSON template and generate:

    python mechanics/build123d/modular_r05.py --profile custom --family shared --measurements mechanics/build123d/filter_profiles/trotec-11e.measurements.json

If the shared body is too small, try `--family compact` (auto-sized to the
measured cartridge), reusing the 63 mm port. A body outside the build envelope
is rejected; it needs a split-body redesign. Null dimensions intentionally
fail validation. Do not order or print the whole body based on a product photo.

## Blower and electrics

The blower stays separate downstream of the clean cap; the same low-voltage
wiring and control concept from [R0.4](cylindrical-r0.4.md) remains applicable.
A high-static-pressure centrifugal blower, not simply a free-air PC-fan flow
rating, should be evaluated. The R0.4 Delta reference is a test candidate only;
do not infer operating flow from the free-air or shutoff endpoint. See [R0.6 blower interfaces](blower-r0.6.md) for two drawing-based preliminary adapter kits and [low-voltage test wiring](../electronics/blower-r0.6.md). Actual blower mating, outlet retention and loaded measurements remain pending; no PCB or mains wiring is added here.

After changing a cartridge, measure pressure drop, real flow with hose/hood,
and capture under actual work geometry, and test leakage/bypass and loaded
filter condition. Use nonhazardous visualization for preliminary airflow tests.
Gas control requires separate assessment; a HEPA label alone is insufficient.
Do not use this prototype for welding, grinding, solvents, sparks or combustion.

## Reproduce

Python build123d 0.10.0, Blender 4.3.2:

    python mechanics/build123d/modular_r05.py --profile all --output build/modular-r05
    blender -b --python mechanics/build123d/make_blender_r05.py -- build/modular-r05/vhbw-shared

The three variants passed CAD solid checks, closed oriented STL edges,
part envelope and assembled/exploded positive-volume intersection checks.
The three shared-part STL hashes match exactly between the two shared filter
profiles. Blender opened each native scene and verified the animation endpoint.
The explosion is an illustration of service positions, not a simulation of
assembly motion/collision through the entire animation. No actual cartridge,
printed fit, airflow, filtration, noise, electrical or VR headset test yet.
