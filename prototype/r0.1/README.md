# R0.1 prototype STL exports

These nine parts are generated from the parametric OpenSCAD model; the exported
STLs are for digital review and fit testing only. Their binary format is derived
from the validated ASCII meshes. Dimensions and mesh checks are recorded in
cad-validation.json. Print fit_coupon.stl first, once the filter is available.
Check the actual cartridge, blower mount, hose, gasket compression, slicer
exclusion zones and assembly before printing the complete enclosure.

The fan adapter is provisional; the unit has not been validated as a protective
device. Do not rely on it for exposure control before practical verification.
Rebuild all parts after changing mechanics/enclosure.scad with python tools/build.py.
