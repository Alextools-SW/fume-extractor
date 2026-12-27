# Validation gates

Status: all physical tests pending. CAD export and mesh checks are digital tests only.

1. Fit: buy/measure 658033 filter, actual corner shape, seal land dimensions, tabs,
   and airflow direction. Print corner coupon; tune clearance and gasket seat.
2. Blower: obtain exact AF00 drawing, measure inlet size/location and mounting
   holes, and revise fan adapter. Check guard, anti-vibration, outlet orientation.
3. Air path: confirm hose ID, use short flexible hose and metal hood; avoid
   constriction and gaps. Hood should be within about 10 cm of solder point
   (UCL guidance). Mount to the side/behind so smoke is pulled away from face.
4. Calculate and measure real flow with calibrated anemometer or duct flow test.
   Nominal Delta free-flow ~102 m³/h and shutoff pressure ~1 kPa are separate
   points. No guaranteed operating flow. For example, 60 m³/h in a 56 mm passage
   is ~6.8 m/s mean velocity, but this is not a safety threshold or measured value.
   Record velocity profile, differential pressure across stages, motor current,
   supply voltage, noise and hood performance. Confirm all expected orientations.
5. Leak/bypass: verify flange and filter seating, even compression and no air
   bypass, including with aged gaskets. Suitable professional filter integrity
   and exposure measurements needed to assert H13 device performance.
6. Carbon: obtain suitability data for the target solder-flux vapours. Ordinary
   carbon does not remove every gas. Determine breakthrough and change interval;
   visible smoke/odour or pressure measurements cannot prove gas removal.
7. Thermal/electrical: measure startup, steady-state current and temperature;
   test power switch/fuse under documented ratings. Guard fan and cover terminals.
   Do not expose plastics to rework hot airflow or use with flammable solvent fumes.
8. Print/assembly: inspect Bambu Studio exclusion zones and supports on each part.
   Build initial stack and do capture tests with a safe visualization/tracer,
   never intentionally generate harmful smoke for testing.
9. Use: safe outdoor discharge preferred. Provide make-up air and prevent exhaust
   re-entry; maintain room ventilation. Do not use recirculation as a guarantee
   of exposure control. Not for industrial/commercial safety compliance.

## Reproducible CAD check

Run python3 tools/build.py. The script exports each part and checks binary/ASCII
STL by bounding box and closed oriented edge topology. A pass establishes only
geometry/export validity; it does not establish fit, strength, hermetic seal or
filter performance. Check physical fit before committing a full print.
