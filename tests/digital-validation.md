# Digital verification — R0.1

OpenSCAD 2021.01, all 9 parts render as STL and pass closed oriented edge topology
and nominal 256 mm print envelope checks, via tools/build.py.

| Part | Bounding box (mm) |
|---|---|
| inlet | 238 × 238 × 90 |
| prefilter chamber | 238 × 238 × 12 |
| support grid | 238 × 238 × 5 |
| carbon chamber | 238 × 238 × 40 |
| HEPA chamber | 238 × 238 × 66 |
| HEPA retainer | 238 × 238 × 5 |
| outlet | 238 × 238 × 72 |
| fan adapter | 140 × 140 × 6 |
| fit coupon | 32.75 × 65 × 18 |

KiCad CLI 10: harness netlist exported and checked by tools/check_electronics.py.
J1.1 -> fuse -> DC switch -> J2.1; J1.2 -> J2.2 return; J2.3 tach unconnected.
No ERC errors; four missing-library configuration warnings remain in this headless KiCad environment. No PCB is designed; component ratings and fit require physical
confirmation. Physical inspection, slicing, leak/flow, filtration and thermal
testing remain pending.
