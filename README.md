# Fume Extractor — modular solder fume capture

Rev 0.7.3 integrated filter foam low-cost module / earlier reference revisions · prototype only · design started 2026-12-27

A single-workstation fume extractor designed for a Bambu Lab P1S (0.4 mm nozzle).
Replaceable consumer HEPA/carbon cartridge; optional additional carbon and prefilter stages.
An external 12 V or 24 V supply powers a documented centrifugal blower, depending on revision. No internal mains
wiring and no custom PCB required for the first prototype.

**Not a validated protective device.** Filter classification relates to the purchased
element, not this assembly. Gas removal, leakage and actual source capture must be
tested. Prefer safely routed outdoor exhaust and maintain room ventilation.

## Current direction: R0.7.3 integrated filter foam

[Compression design and sealing assumptions](docs/budget-r0.7.3.md) · [Updated CAD and Blender](prototype/r0.7.3/README.md).

The cartridge has approximately 0.5 mm protruding integral foam on each end. Remove duplicate gaskets, target 0.25 mm compression per face and fix the lid gap with printed stops. Actual compression and sealing remain unverified. R0.7.2 cap geometry unchanged.

## R0.7.2 measured filter envelope

[Measured filter geometry and seal assumptions](docs/budget-r0.7.2.md) · [Updated CAD, filter fit coupon and Blender](prototype/r0.7.2/README.md).

User-measured cartridge OD 131.75, ID 86.92, height 92.77 mm. Rebuilt 38/50 mm variants and added filter seat coupon. R0.7.1 fan mounting unchanged. Filter seal lands, fit and performance remain unverified.

## R0.7.1 measured blower mount

[Measured geometry and fit checks](docs/budget-r0.7.1.md) · [Updated cap, fit coupons and Blender](prototype/r0.7.1/README.md).

User-measured 120 mm base, 105 mm corner pitch, 76.7 mm intake and 33 mm mounting distance. Three corner posts with blind M4 pilots replace the previous fan mount. Existing R0.7 chamber and nozzles unchanged. Physical fit and actual filter dimensions pending.

## R0.7 low-cost first prototype

[Budget BOM and purchase links](docs/budget-r0.7.md) · [CAD/Blender downloads](prototype/r0.7/README.md) · [Parametric CAD](mechanics/build123d/budget_r07.py).

User-selected Amazon filter B0F7LJ7K46, inexpensive M-FAN DB12032B24HA, two-part printed housing with direct-mounted blower, 50 or 38 mm standard suction hose and interchangeable wide/focused nozzles. Exact filter size, fan fit, sealing and performance remain unverified. Earlier modular options remain available.

## R0.6 modular blower interfaces

[Blower selection, mounting and test plan](docs/blower-r0.6.md) · [CAD/Blender downloads](prototype/r0.6/README.md) · [Low-voltage electronics](electronics/blower-r0.6.md).

Two Delta radial blower variants (12 V and 24 V) have interchangeable hose adapters, fit coupons, shared feet and an optional differential-pressure tap spool. The 24 V fan is the preferred clean-air test candidate. Actual fan mating and outlet retention need physical verification before operation.

## R0.5 interchangeable filter module

[Modular design and compatibility limits](docs/modular-r0.5.md) · [CAD/Blender downloads](prototype/r0.5/README.md) · [build123d source](mechanics/build123d/modular_r05.py).

The shared body, cap and 63 mm side port fit two documented radial cartridge envelopes with replaceable upper/lower adapters. A shorter body is available; Trotec support requires actual measurements. CAD geometry is tested, physical fit and filtration are not.

## R0.4 cylindrical cartridge module

[Design, BOM, electronics and test plan](docs/cylindrical-r0.4.md) · [CAD/Blender exports](prototype/r0.4/README.md) · [build123d source](mechanics/build123d/cylindrical_r04.py).

Selected test cartridge: vhbw CONOPU-compatible Ø131 × 93 mm HEPA/carbon. The two-part module has interchangeable 63 mm hose connections; the blower, hood and wiring are not part of this CAD release. All physical fit and extraction tests remain pending.

## R0.3 compact CAD workflow pilot

[Compact filter options and CAD workflow](docs/compact-r0.3.md) · [STEP/STL and GLB demo exports](prototype/r0.3/README.md) · [build123d source](mechanics/build123d/compact_demo.py).

The smaller version is an exploratory prototype, not a replacement for the
R0.2 reference until actual filter fit, flow and protection are verified.

## R0.2 budget experiment

Use the existing combination filter alone for initial fit/flow tests, with an
optional coarse prefilter, direct printed mouth and standard 120 mm 12 V fan mount.
See [budget design, components and prices](docs/budget-r0.2.md) and
[three new prototype STL exports](prototype/r0.2/README.md). Fan selection
and gas capture are not validated; R0.1 remains an alternate higher-pressure test configuration.

## R0.1 reference layout

- [Component choices and prices](docs/bom.md)
- [Design and assembly](mechanics/README.md)
- [Parametric OpenSCAD model](mechanics/enclosure.scad)
- [Electronics, wiring and control](electronics/README.md)
- [Prototype verification](tests/validation.md)
- [Build script](tools/build.py)
- [R0.1 prototype STL exports](prototype/r0.1/README.md)
- [Digital validation results](tests/digital-validation.md)
- [Agent instructions](AGENTS.md)

R0.1 air path: metal capture hood → 63 mm nominal flexible hose → inlet plenum → replaceable
prefilter → refillable granular carbon → Schwaiger 658033 combined H13/carbon
cartridge (also catches dust from the upstream carbon bed) → outlet plenum →
centrifugal blower → guarded exhaust (prefer connection to outdoor exhaust).

No filter or blower has been physically obtained or measured. Check the filter's
edge shape, sealing face and airflow direction, and the blower intake/mounting
drawing before printing all parts. The released STL parts are prototype geometry,
not fabrication approval.
