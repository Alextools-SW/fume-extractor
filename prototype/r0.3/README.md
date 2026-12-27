# R0.3 compact CAD workflow pilot

This is a geometry/format demonstrator, not a ready-to-print fume control device.

- compact-cad.zip: STEP assemblies (assembled and exploded), individual STEP
  and STL files, digital validation results.
- compact-vr.zip: assembled.glb and exploded.glb, verified importing into
  Blender. OpenXR headset inspection needs local runtime setup; not tested.
- [Design notes](../../docs/compact-r0.3.md)
- [Editable Python source](../../mechanics/build123d/compact_demo.py)

The reference filter, seal profile, fan details, protection, carbon treatment
and mechanical performance are not validated. Do not print/build until the
actual purchased parts have been measured and design reviewed.

## Native Blender file

[compact-extractor.blend](compact-extractor.blend) opens directly in Blender 4.3.2 and contains eight individually named mesh objects and an exploded-view animation (frame 1 assembled, 90 exploded, 180 assembled). Choose File → Open for the .blend file; for GLB unzip compact-vr.zip and use File → Import → glTF 2.0. The native file was reopened and the animation endpoints verified (165 mm, 315 mm, 165 mm tall). VR hardware was not tested. Rebuild with the [Blender export script](../../mechanics/build123d/make_blender.py) using both original GLBs.
