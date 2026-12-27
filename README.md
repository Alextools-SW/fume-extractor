# Fume Extractor — modular solder fume capture

Rev 0.1 · prototype only · design started 2026-12-27

A single-workstation fume extractor designed for a Bambu Lab P1S (0.4 mm nozzle).
Replaceable consumer HEPA cartridge, refillable carbon bed and replaceable prefilter.
An external 24 V supply powers a documented centrifugal blower. No internal mains
wiring and no custom PCB required for the first prototype.

**Not a validated protective device.** Filter classification relates to the purchased
element, not this assembly. Gas removal, leakage and actual source capture must be
tested. Prefer safely routed outdoor exhaust and maintain room ventilation.

## Layout

- [Component choices and prices](docs/bom.md)
- [Design and assembly](mechanics/README.md)
- [Parametric OpenSCAD model](mechanics/enclosure.scad)
- [Electronics, wiring and control](electronics/README.md)
- [Prototype verification](tests/validation.md)
- [Build script](tools/build.py)
- [R0.1 prototype STL exports](prototype/r0.1/README.md)
- [Digital validation results](tests/digital-validation.md)
- [Agent instructions](AGENTS.md)

Air path: metal capture hood → 63 mm nominal flexible hose → inlet plenum → replaceable
prefilter → refillable granular carbon → Schwaiger 658033 combined H13/carbon
cartridge (also catches dust from the upstream carbon bed) → outlet plenum →
centrifugal blower → guarded exhaust (prefer connection to outdoor exhaust).

No filter or blower has been physically obtained or measured. Check the filter's
edge shape, sealing face and airflow direction, and the blower intake/mounting
drawing before printing all parts. The released STL parts are prototype geometry,
not fabrication approval.
