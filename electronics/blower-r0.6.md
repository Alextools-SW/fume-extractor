# R0.6 low-voltage blower test circuit

## Minimum first prototype (no PCB, no ESP32)

    Certified external 24 V DC / >=3 A adapter (or 12 V / >=3 A for delta12)
       + -> keyed rated DC connector -> DC fuse -> DC rated ON/OFF -> red fan lead
       - ----------------------------------------------------------> black fan lead
       blue tach -> insulate individually (unused)

Check model and label before connection. Delta drawings show red +, black -,
blue tach for the two exact AF00 SKUs. Confirm actual wire pinout. Use separate
keyed connectors/labels for voltage variants. Cable/connector/switch/fuse-holder
rated for DC voltage and startup current, strain relief, insulated enclosure;
verify startup before finalizing protection. Start with about 3 A fuse bench
candidate only if the measured startup, adapter characteristics and fuse
time-current curve permit; never oversize beyond wiring/connector ratings.
Nominal max label currents 1.8 A / 1.92 A on the drawings. Use short 0.5–0.75
mm² main DC wiring and mechanically secure connections. No internal mains.
Inspect temperature and supply stability in a guarded clean-air test.

## Speed regulation

AF00 has a tach output, not speed-command PWM. Do not connect ESP32 PWM to
blue wire or chop fan DC power. Initial characterization at 12 V / 24 V
nominal. For bench speed experiments use a current-limited adjustable regulated
DC supply within the manufacturer operating range (12 V fan 7–13.2 V;
24 V fan 14–27.6 V), starting at rated voltage. A low voltage may not start
reliably or maintain capture. Only after measured performance and restart
checks select an enclosed, adequately thermally rated DC regulator or a
different documented PWM-control blower. Do not promise a safe minimum speed
until measured. Do not need a custom PCB at this stage.

## Optional pressure monitor (deferred; ESP32 already available)

Two pressure taps in clean-air test duct, one immediately before and one after
the cartridge housing, connected to a differential manometer. First use a
manometer (range at least ±2 kPa) as a reference and measure flow independently.
Optional MPXV7002DP ±2 kPa 5 V analog sensor:
https://www.st.com/resource/en/datasheet/mpxv7002dp.pdf
P1 to higher pressure (dirty side), P2 to lower pressure (clean side).
Nominal transfer Vout/Vs = 0.5 + 0.2 * pressure_kPa.
Do not connect a 5 V analog output directly to an ESP32 ADC. Use a buffered
or high-impedance divider (e.g. 47k/68k with 100 nF at ADC; nominal factor
0.591) with verified source current/load, common ground and calibrated ADC,
regulated 5 V with manufacturer decoupling. Verify maximum possible ADC
voltage and the exact dev-board input range, measure supply and actual
resistor ratio. Add the sensor only after validating prototype flow; sensor
has accuracy and contamination limitations. Route the pressure lines away
from hot/condensing vapours; avoid contaminating sensor; no claim of
continuous safety monitoring. Zero pressure with both ports at same pressure
before measuring. A differential reading depends on flow; reduced fan speed
or blockage can change it. Compare at same independently measured flow.
No alarm threshold assigned; no sensor firmware or PCB until hardware and
operating point measured.

## Planning extra materials (not verified quotes)

- certified matching power adapter: EUR 12–25
- switch, fuse, keyed connectors, wire/strain relief: EUR 5–12
- gasket, fasteners, clamps, safe guards: EUR 8–20
- optional manometer and pressure sensor are measurement equipment, not
  required to safely wire the basic prototype.
