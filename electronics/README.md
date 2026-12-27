# Electronics — R0.1 (prototype)

No internal mains. Start with factory 24 V adapter and blower constantly driven
at its verified nominal 24 V. Add speed control only after the actual blower
version and its regulation method are confirmed.

## Power path
```
Certified external 24 V DC / 2.5 A supply
       +24V ── DC input ── F1 ── S1 ── blower + (red per actual datasheet)
         0V ─────────────────────────── blower - (black per actual datasheet)
                                       blower tach ── insulated / TP1 (not powered)
```
Verify polarity with multimeter and exact manufacturer pinout before connection.
Do not assume tach output voltage/tolerance or PWM control from a 3-wire fan.
Tach is only an optional speed feedback; it does not prove that the filters are
clear or airflow adequate. No third lead connected to a controller in R0.1.

- PS1 Mean Well GST60A24-P1J, 24 V 2.5 A, external; verify power and polarity.
- B1 Delta BFB1224GH-AF00, 24 V 1.6 A 38.4 W.
- F1 nominal candidate 2 A slow-blow, DC-rated holder and fuse; adjust after measuring startup
  and confirming conductor/connector ratings. Never bypass it.
- S1 mechanical DC-rated switch >=3 A at >=30 VDC.
- J1/J2 rated connectors >=3 A at 24 VDC, keyed where possible. Use 0.5 mm²
  stranded conductors, strain relief and insulated crimp or terminals.
- A 2.5 A supply has 0.9 A nominal current margin; startup behavior unknown.
- Enclose all terminals; external adapter mains connection as supplied, no modification.

Optional future control: select fan with manufacturer-documented voltage or PWM
control, then use an appropriately rated adjustable DC stage or PWM input, not
unverified PWM power chopping of a BLDC fan. Prototype regulator must hold
adequate capture at all settings and fail safely. Add differential pressure
monitoring and independent airflow measurement only after characterizing clean
and loaded filters. A pressure reading or a tach signal does not detect gas
filter breakthrough. No automatic claim of safe air.

The initial KiCad schematic is a functional low-voltage wiring diagram, not a PCB.
