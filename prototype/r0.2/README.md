# R0.2 budget prototype geometry

See [design and BOM](../../docs/budget-r0.2.md). Three new prototype parts,
validated digitally for closed edges and nominal P1S print envelope:

- budget_inlet: 238 × 238 × 72 mm; printed direct capture transition.
- budget_outlet: 238 × 238 × 72 mm; integrated standard 120 mm fan mount
  (105 mm hole pitch, 114 mm nominal opening — verify against real fan).
- budget_guard: 120 × 120 × 15 mm; exhaust-side grille with stand-off.

Reuse hepa_chamber.stl, hepa_retainer.stl and fit_coupon.stl in R0.1. The optional
prefilter parts are also in R0.1. No separate carbon chamber for initial testing.
All physical fit, thermal, guard, leak, actual airflow and filtration tests are
pending. Do not rely on this prototype for exposure protection. No hot rework
air directed at plastic; use a suitable heat-resistant capture extension.
Print and check the existing fit coupon first. Use actual measured hardware
and adjust clearance/seals prior to full build. Build with python tools/build.py --budget.
