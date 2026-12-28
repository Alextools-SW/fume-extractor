# R0.5 filter module

Read [design, fit limits and verification](../../docs/modular-r0.5.md) before printing.

- [Shared housing, vhbw Ø131 × 93 cartridge](vhbw-shared-cad.zip) — suggested initial geometry if flexibility matters.
- [Same shared housing, Airtok Ø141 × 155 cartridge](airtok-shared-cad.zip) — second geometry test.
- [Short housing, vhbw Ø131 × 93 cartridge](vhbw-compact-cad.zip) — smaller but less future flexibility.
- [Native Blender scene](modular-extractor.blend) — shared housing / vhbw; press Space to play; frame 1 assembled, 90 exploded, 180 assembled. Blender 4.3.2. Meshes individually named, material colors and metric scene scale.
- [Parametric build123d source](../../mechanics/build123d/modular_r05.py)
- [Trotec measurement template](../../mechanics/build123d/filter_profiles/trotec-11e.measurements.json)

Each ZIP contains individual printable STL/STEP parts, assembly and exploded
STEP/GLB, and validation.json. The reference cartridge and compressed gasket
representations are assembly geometry only. Only five structural parts are
exported as STLs. All variants passed digital geometry checks; physical fit
and airflow are untested. The filter, blower, hoses, hood and wiring are not
included in the printed assembly.
