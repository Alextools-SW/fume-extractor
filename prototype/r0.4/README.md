# R0.4 — compact cylindrical cartridge module

**Geometry demonstrator only, not a validated fume extraction device.** Measure
the purchased filter and hose first. The exact blower adapter, guard, capture
hood and electrical enclosure are not yet included.

- [cylindrical-cad.zip](cylindrical-cad.zip): individual STEP/STL solids, assembled
  and exploded STEP/GLB, validation JSON.
- [cylindrical-extractor.blend](cylindrical-extractor.blend): Blender 4.3.2 native
  scene with six named objects and an assembled/exploded/assembled animation
  (frames 1/90/180); open via File > Open. No glTF import needed.
- [validation.json](validation.json): digital geometry and format checks.
- [Design, BOM, electronics and test plan](../../docs/cylindrical-r0.4.md).
- [Parametric build123d source](../../mechanics/build123d/cylindrical_r04.py).
- [Blender export script](../../mechanics/build123d/make_blender_r04.py).

Nominal assembled envelope: 202 × 184 × 149.9 mm, excluding blower, hood, hoses,
fasteners and wiring. Two solid print candidates; both fit the nominal P1S
envelope, but slicer support and physical fit are untested. No physical or VR
headset test performed. Blender and both GLBs were opened and animation endpoint
verified. CAD joints define service separation only after removing fasteners.
