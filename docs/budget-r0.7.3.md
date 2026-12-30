# R0.7.3 — use the cartridge's integrated foam seals (2026-12-30)

User confirms both ends have soft, compressible foam extending about 0.5 mm
above the rigid rim. Measured cartridge envelope includes foam: 131.75 OD,
86.92 ID, 92.77 mm height. Both ends are visually identical.

Remove the two separate filter gaskets from the R0.7.2 concept. Target
initial compression of 0.25 mm on each integrated foam face, i.e. 0.50 mm
total. This is a geometric trial setting, **not** a confirmed material
compression specification or a measured airtight seal. The rigid-height
reference is 91.77 mm (inferred from both protrusions), modeled exposed foam
0.25 mm per end. Foam shapes move with the cartridge in the explosion.
Foam land sketch OD 129.75 / ID 88.92 remains approximate; actual foam
footprint was not measured, but seating faces span the nominal cartridge rim.

Stack (mm):
- Floor seating surface Z=5.
- Free cartridge height 92.77; nominal compressed height 92.27.
- Cap seating surface Z=97.27; housing flange face Z=95.27.
- Three integral 2 mm hard-stop pads outside the housing gasket and bolt
  holes set the closed cap gap nominally, protecting against excessive
  compression. Pads at 0/120/240 degrees, OD 6 mm.
- Separate housing-to-lid gasket and blower-to-lid gasket still required;
  R0.7.1 fan interface unchanged. Housing gasket target compressed thickness
  2 mm; select compatible compressible stock of sufficient initial thickness
  (e.g. 2.5–3 mm only if its material compression specification permits).
  Do not tighten forcefully if the cap cannot reach the stops. Check local
  flatness/warp and actual flange gap; shim or adjust the model if necessary.
- Overall assembled nominal dimensions with reference blower 198.875 x 184 x
  159.27 mm. 38 or 50 mm hose selectable. R0.7.2 filter seat and R0.7.1
  blower pattern/post coupons remain applicable.

Before full print, check fit coupons and actual cartridge height across both
ends. After printing, check seat compression/contact uniformly around the
circumference, verify no bypass at the filter and flange; adjust geometry or
appropriate gasket stock if insufficient or too tight. A 0.25 mm compression
target is small relative to printing and cartridge variation. Never use
fasteners to force the cartridge to fit.

Exhaust nozzle dimensions/retention still provisional pending actual
measurements. Fan reference is not real housing geometry. The clean-air bench
test must establish actual flow, leakage and source capture. Prefer safely
routed outdoor exhaust and room ventilation; this is not a validated
protective device for solder fumes. Guard blower and secure connections before
powering. No welding/cutting/grinding/combustion.

## Regenerate and validate

```sh
python mechanics/build123d/budget_r073.py --hose-od 50 --output build/budget-r073-50
python mechanics/build123d/budget_r073.py --hose-od 38 --output build/budget-r073-38
blender -b --python mechanics/build123d/make_blender_r073.py -- build/budget-r073-50
```

Both hose variants passed valid single-solid, oriented watertight STL,
nominal part-envelope and static assembled/exploded overlap checks.
Native Blender saved/reopened, animation endpoint verified. This is a
digital geometry test, not a seal or hardware validation.
