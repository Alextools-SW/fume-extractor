# R0.7.1 — measured blower corner mount (2026-12-29)

Supersedes only the fan cap/mount of R0.7. User measurements:
120 × 120 mm base; 76.7 mm intake diameter; 105 × 105 mm corner pitch;
center 60 mm from left and 55 mm from bottom base edges in the intake-facing
photo; 4.5 mm corner holes; mounting surface 33 mm above intake face.

The three corner holes in the square rear baseplate are used instead of the
six through-body holes. Assuming the photo orientation (outlet left, missing
corner upper left), the model flips about X when placing the intake face down.
The hole centers relative to intake center as viewed from above the cap are
(-52.5,+47.5), (+52.5,+47.5), (+52.5,-57.5) mm. Rear-view photo or pattern
coupon should confirm handedness before printing the lid.

The direct cap has a nominal 78 mm throat, 94/78 mm OD/ID gasket (assumed
2 mm compressed; confirm flat sealing land and free impeller clearance), and
three 12 mm-diameter integral posts. Post tops are 60 mm above cap underside
(25 mm inlet seat + 2 mm compressed gasket + 33 mm mounting distance).
Blind 3.3 mm-diameter, 12 mm-depth pilots for M4 hand tapping; verify tap fit
and strength on coupon. Do not drill through the cap. M4 screws/washers pass
through the rear mounting holes and terminate in the posts; actual screw length
depends on measured baseplate thickness and washer thickness. Tighten evenly
without distorting the enclosure or impeller. A metal insert can be used if
appropriately sized, but its pilot must be regenerated to match its datasheet.
Posts and threads are outside the sealed air passage, and there is no hole into
the dirty chamber at the post locations.

## Print before full cap

1. Print the 4 mm-thick corner-pattern coupon; hold it against the rear base
   with the holes aligned. It is not a running adapter.
2. Print the single 12 × 33 mm post coupon; place it between the corner mounting
   face and the intake plane, verifying that the volute, lower ears and wiring
   do not collide. Verify M4 tap and screw retention. If not enough clearance,
   revise post shape/dimensions rather than forcing it.
3. Check 94/78 gasket land and the actual filter OD/ID/H and end rims. Only then
   print the full cap and chamber. Genuine full fan geometry is not available:
   assembly contains a simplified body and rear plate, not an actual volute.
   Static CAD checks cannot establish clearance to the real housing.

R0.7 chamber and nozzles unchanged; this cap fits both 38 and 50 mm R0.7
chamber variants for the same nominal filter. Exact Amazon filter geometry,
outlet fit, positive exhaust retention, sealing, guarded operation, flow and
exposure control remain unverified. Exhaust still uses provisional R0.7 geometry.
Keep the blower off until securely assembled and guarded; HEPA/carbon is not
proof of safe recirculation. Prefer safe outdoor exhaust and room ventilation.

Rebuild:
```sh
python mechanics/build123d/budget_r071.py --hose-od 50 --output build/budget-r071
blender -b --python mechanics/build123d/make_blender_r071.py -- build/budget-r071
```
Build123d 0.10.0, Blender 4.3.2. Valid single-solid prints, oriented closed
STL edges, fit envelope, central passage and nominal assembled/exploded
static overlap checks passed; Blender reopened and explosion endpoint checked.
