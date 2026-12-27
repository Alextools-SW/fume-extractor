# Rev 0.1 selection (2026-12-27)

**Current cost-down candidate: see [R0.2 budget design and BOM](budget-r0.2.md).**
This original higher-pressure configuration is retained for comparison.

Prices observed in supplier search results; availability, shipping, and total cost
can change. No purchases made.

| Ref | Item | Dimensions / specification | Price incl. VAT where known | Status |
|---|---|---|---:|---|
| F1 | Schwaiger 658033 (EAN 4004005658033) H13 + activated carbon | 207 × 207 × 57 mm, 315 g | €15.50 | selected, physical fit and sealing face pending |
| F2 | 4 mm pellet-form carbon for air filtration | 1 kg pack; bulk density about 530 kg/m³ | €11.99 | prototype media; gas suitability not demonstrated for flux |
| F3 | AS Luftfilter G2 coarse prefilter mat | 500 × 500 × approx. 10 mm, cut to chamber 208 × 208 | €2.00 | selected candidate; confirm actual thickness |
| F4 | Stainless retaining mesh | apertures 0.5–1 mm, cut to cover 208 × 208, two pieces | €5–10 budget | mechanical retention both sides; no loose granules |
| B1 | Delta BFB1224GH-AF00 (tach) | 24 V, 1.60 A, 38.4 W; 120 × 92 × 32 mm per Delta; 101.9 m³/h nominal free flow per distributor, 1019.8 Pa at shutoff; 65 dBA | €43.85 | selected candidate; validate exact drawing, stock and pressure-flow curve |
| PS1 | Mean Well GST60A24-P1J | external 24 V DC, 2.5 A, 60 W, 5.5 × 2.1 mm plug | €19.90 | selected; AC cord separate |
| J1 | Rated DC input jack and strain relief | 5.5 × 2.1 mm mating, >=3 A at 24 VDC | €3–5 budget | select matching polarity, use rated connector |
| F5/S1 | DC fuse/holder + DC rated on/off switch | provisional 2 A slow-blow (review measured startup), switch >=3 A 30 VDC, use certified fuse with interrupt rating | €5–8 budget | BOM candidates, not locked |
| H1 | Flexible hose, metal capture hood, hose clamps | 63 mm nominal ID; 0.8–1 m; hood heat-resistant, no PLA/PETG near hot air | €15–25 budget | choose actual hose ID before printing spigots |
| M1 | PETG, neoprene/EPDM or closed-cell silicone gasket tape, M4 screws/washers/nuts | 238 mm max flange; 3 mm gasket stock; thickness / clamp compression TBD | €15–25 budget | print parameters and hardware pending |

Total planning range: roughly €130–170 plus shipping / measurement tools.
The chosen blower and external supply account for ~€64. Costs may exceed a budget
commercial unit; the objective is serviceability and replaceable inexpensive filters,
not a guaranteed lower first-purchase price.

## Sources
- Schwaiger product: https://schwaiger.de/products/hepa-h13-aktivkohlefilter-1
- Schwaiger dimensional datasheet: https://download.schwaiger.de/datasheets/658033_4004005658033.pdf
- Carbon: https://www.luftundklima24.de/Aktivkohle-Pellets-Geruchsfilter-4-mm-1-kg-Luftfilter
- Prefilter (G2, 500 × 500 × approx. 10 mm): https://www.as-luftfilter.de/filtermatten-zuschnitte-g2-m5/filtermatten-zuschnitte-g2/filtermatten-zuschnitt-gueteklasse-g2-abm-500-x-500-mm.html
- Delta manufacturer: https://www.delta-fan.com/BFB1224GH-AF00.html
- Delta detailed drawing (mirror, check with manufacturer before release): https://www.y-ic.it/datasheet/93/BFB1224GH-AF00.pdf
- Distributor: https://www.digikey.de/de/products/detail/delta-electronics/BFB1224GH-AF00/2560699
- Hose example 63 mm ID, neoprene-coated, €18.45 (verify length and fit): https://www.bat-motorsport.de/63mm-air-flex-neopren-neo-1-belueftungsschlauch-absaugschlauch-entlueftungsschlauch
- Supply: https://www.berrybase.de/meanwell-gst60a24-p1j-schaltnetzteil-24v-dc-2-5a-mit-hohlstecker-5-5x2-1mm
- P1S 256 mm nominal envelope: https://store.bblcdn.eu/s8/default/9b83903e9e4d42f3ab06cd437508bf80/bambu-lab-P1S-tech-specs.pdf
- HSE source capture and filter limitations: https://www.hse.gov.uk/asthma/solderers.htm
- MIT EHS: https://ehs.mit.edu/wp-content/uploads/EHS-0167.pdf
- UCL capture hood guidance: https://www.ucl.ac.uk/safety-services/policies/2023/nov/local-exhaust-ventilation-lev

## Alternatives
If 658033 becomes unavailable, replace the cartridge chamber and adapter rings,
not the entire stack. Do not assume that another H13-marketed filter has equal
shape, resistance or filtration. Require dimensions, actual frame, filter
classification and supplier availability. If the combined cartridge restricts flow
too much, choose a larger face area or split enclosure rather than using a weak fan.
The Delta 2-wire GH-A is a fallback if tach is not needed; 24 V operation only
unless a speed-control method is verified.
