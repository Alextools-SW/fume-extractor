# Compact filter and CAD workflow pilot — R0.3

R0.3 explores a smaller cartridge and native solid CAD. R0.1/R0.2 remain
available; no production filter or motor change is locked.

## Filter options

| Candidate | Published outer dimensions | Class evidence | Price lead |
|---|---|---|---:|
| Schwaiger 658033 | 207 × 207 × 57 mm | H13 and carbon per manufacturer | €15.50 |
| Kärcher VC 2 original 2.863-237.0 | 156 × 109 × 25 mm | H13 (EN 1822:1998), manufacturer | €14.53–15.24 |
| Kärcher VC 3 original 2.863-238.0 | Ø125 × 29 mm, annular | H13 (EN 1822:1998), manufacturer | €13.80–15.22 |
| Dreame T20 compatible (user-mentioned type) | varies; one supplier lists Ø95 outer, Ø68 inner ×65 mm | no class stated for that example; exact Amazon SKU dimensions/class not verified | €20.35 / 3 at example supplier |

Vacuum cleaner filters are plausible candidates, but are generally paired with
a higher-pressure motor and have unknown pressure-drop curves here. Smaller
outer dimensions are not equivalent to lower media area (pleat depth and
geometry matter). VC2 external projected face area is about 170 cm² vs
Schwaiger ~428 cm². At a hypothetical 60 m³/h, gross face velocities are
~0.98 and ~0.39 m/s respectively. These are geometric comparisons, not measured
flow, media velocity, efficiency or a performance guarantee.

Use VC2 as the **parametric test envelope** because the flat rectangular shape,
manufacturer H13 claim and price are documented; VC3 and a measured cylindrical
cartridge could be alternate carriers. Neither vacuum filter is documented
as an activated carbon filter for solder fumes. Preserve room ventilation;
for initial flow tests use no intentionally generated hazardous fumes, and
prefer safe outdoor exhaust. A separate, suitable gas adsorbent module would
be required for any proposed recirculation; its breakthrough/capacity and
overall capture must be demonstrated, not inferred from absence of odor.
Inspect the actual seal land, clips, flow direction, pleat geometry, gasket
compression and fit before refining or printing. Do not rely on this prototype
for exposure control. Test real clean/loaded-filter pressure drop and actual
hood flow. Do not use compressed air/wash these filters after solder-fume use.

## CAD decision

- **build123d** (Python/OCCT) for editable, parametric source in Git, exact B-rep
  geometry, reusable component and joint definitions, automated dimension,
  solid validity and interference checks. Tests use v0.10.0, whose API uses
  connect_to; later releases may use attach. Pin the version.
- FreeCAD for GUI CAD, inspection of STEP and optional native Assembly model
  if an interactive constraint solver or dragging links is needed. STEP exports
  contain geometry and positions, **not** editable FreeCAD feature histories
  or live joints. A native FCStd assembly must be created separately.
- Blender for realistic renders, animations and OpenXR scene inspection; not
  the mechanical source of truth. GLB is visual mesh geometry, not CAD joints.
  Interactive VR joint manipulation would need a separate application/rig.
- CadQuery is a viable Python/OCCT alternative with assembly constraints; no
  need to maintain both libraries. OpenSCAD remains as legacy reference.

## Workflow pilot

Source: mechanics/build123d/compact_demo.py. Run from repository root:

    python -m venv .venv
    # Activate the virtual environment appropriate for your OS.
    pip install -r mechanics/build123d/requirements.txt
    python mechanics/build123d/compact_demo.py

Exports in build/compact-cad: three printable-geometry candidates as STEP/STL,
assembled and exploded STEP/GLB, validation JSON. The service joint demonstrates
85 mm separation along the filter-change axis after removing bolts. This is
a motion definition in source, not a fully engineered sliding mechanism.
The fan and filter are simplified reference envelopes; no final stand,
fan guard, carbon cassette or hinge is yet included. 176 × 140 × 165 mm
assembled envelope with nominal 120 × 38 mm fan; 176 × 140 mm footprint vs 238
mm square R0.2. The filter gasket is a 3 mm reference ring, not an actual
qualified seal. Hot-air rework requires suitable heat-resistant capture.

Digital checks, 2026-12-27: three valid single OCCT solids, bounding boxes
within nominal P1S envelope; no positive-volume part intersections detected
among the nominal assembled references. Both GLBs imported into Blender 4.3.2
with 8 mesh objects and nominal envelope 0.176 × 0.140 × 0.165 m / exploded
0.176 × 0.140 × 0.315 m. Assembly source uses seven children (fan reference
has two solids). Compound root color warnings during export; individual
materials present. VR hardware and FreeCAD native joint editing not tested.
No slicer, physical fit, load, flow, leakage, thermal or gas tests performed.

## Sources

- User's Amazon candidate: https://www.amazon.de/dp/B0DSW1LFYB
- Dreame compatible example (explicitly no stated filter class): https://www.staubbeutel-spezialist.de/de/e-shop/xiaomi-1/dreame-t20-4/
- Kärcher VC2: https://www.karcher.com/de/de/home-and-garden/produkte/hepa-13-filter-p28632370
- VC2 price: https://marini24.de/werkzeuge-heimwerken/kaercher-hepa-13-filter-vc-2
- Kärcher VC3: https://www.karcher.com/de/de/home-and-garden/produkte/hepa-13-filter-p28632380
- VC3 price: https://www.electronic4you.de/karcher-hepa-13-filter-vc-3-263681.html
- Schwaiger: https://schwaiger.de/products/hepa-h13-aktivkohlefilter-1
- Soldering guidance: https://ehs.utoronto.ca/wp-content/uploads/2018/12/Soldering-Guidelines-20181206.pdf
- build123d joints: https://build123d.readthedocs.io/en/stable/how_to/joints.html
- build123d export: https://build123d.readthedocs.io/en/stable/how_to/import_export.html
- FreeCAD assembly: https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Assembly_Workbench.md
- Blender VR: https://docs.blender.org/manual/en/latest/addons/vr_scene_inspection.html
