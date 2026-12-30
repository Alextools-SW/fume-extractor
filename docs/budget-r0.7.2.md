# R0.7.2 — measured filter envelope (2026-12-30)

R0.7.1 corner-mount blower interface remains unchanged. User now measured
the purchased DH-JH01/DH-JH06-compatible cartridge:
- OD 131.75 mm
- bore ID 86.92 mm
- overall height 92.77 mm

CAD uses these exact envelope dimensions. Locator rim ID 133.75 mm
(1 mm radial clearance); chamber ID 151.75 mm (10 mm nominal radial
air gap); chamber OD 159.75 mm, flange OD 184 mm, chamber height 99.77 mm
and cap mating face 101.77 mm above bottom. Filter center bore 86.92 mm
transitions to the previously measured blower's 78 mm throat.

**Gasket lands not measured.** The filter-facing gasket sketch uses OD
129.75 / ID 88.92 mm, 2 mm assumed compressed thickness, with the
provisional assumption of identical, rigid and continuous circular
end lands on both ends. This is not a verified gasket specification.
Obtain photos of both ends and measure the actual rigid sealing lands
(inner/outer diameters), and determine whether an existing foam seal is
already included in the 92.77 mm height. If already present, do not add
another seal indiscriminately; adjust stack height and compression.
Keep the lower central bypass closed, and seal the upper bore separately
from the housing flange.

New filter seat fit coupon: locator ring + open seat, reproduces
the nominal top opening and rim. Test on both filter ends with blower off.
It checks diameter and seating, not airtightness or gasket compression.
The R0.7.1 fan pattern and post clearance coupons still apply unchanged.

Both 38 and 50 mm hose sets are generated; if reusing a different hose,
measure hose end inside diameter and regenerate using --hose-od.
Only the chamber and filter-side portion of the cap changed; nozzle and
exhaust files retain provisional R0.7 outlet geometry. Do not print the
complete assembly until both filter seating and actual fan-post clearance
are checked. Exhaust geometry/retention, guarded operation, airflow,
leakage and gas removal remain unverified. Prefer safe outdoor exhaust
and room ventilation; this is not a validated protective device.

```sh
python mechanics/build123d/budget_r072.py --hose-od 50 --output build/budget-r072-50
python mechanics/build123d/budget_r072.py --hose-od 38 --output build/budget-r072-38
blender -b --python mechanics/build123d/make_blender_r072.py -- build/budget-r072-50
```

Source: user's direct physical measurements in conversation.
