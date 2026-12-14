# Connector and assembly review — v2.0

Scope: what JLCPCB can place for this board, and what the owner connects or
solders. This supersedes any earlier v1.0-based note of the same name.

## JLCPCB SMT assembly — front side only (the whole BOM/CPL)

All six SMD parts are on the front. These are the only parts in the assembly
BOM and CPL.

| Ref | Value | Footprint | LCSC | JLCPCB library | Verified |
| --- | --- | --- | --- | --- | --- |
| R1, R2, R3 | 4.7 kΩ 0805 1% | R_0805_2012Metric | C60816 (YAGEO RC0805FR-074K7L) | Extended | MPN reused from v1.0 (validated); stock to confirm |
| C1, C2 | 10 µF 0805 25 V X5R | C_0805_2012Metric | C15850 (Samsung CL21A106KAYNNNE) | **Basic** | Confirmed Basic at LCSC/JLCPCB; stock to confirm |
| D1 | Blue LED 0805 | LED_0805_2012Metric | C2293 (Hubei KENTO KT-0805B) | Extended | Candidate; blue LEDs are not a Basic category; stock/polarity to confirm |

No back-side SMD, no reflow of through-hole parts. Confirm part rotations and
D1 polarity in the JLCPCB placement preview before assembly.

## Owner-soldered and plug-in parts (not placed by JLCPCB)

| Part | v2.0 footprint | Decision |
| --- | --- | --- |
| J1, J2 — ESP32-32U DevKit sockets | PinSocket_1x19_P2.54mm (THT, 1.0 mm drill) | Standard 2.54 mm through-hole female header, hand-soldered. **Replaces** v1.0 Mill-Max 834 (finished 1.17 mm, tighter than JLCPCB standard). |
| J3, J4 — nRF24L01+ sockets | PinSocket_2x04_P2.54mm (THT, 1.0 mm drill) | Standard 2×4 2.54 mm through-hole socket, hand-soldered. |
| J5 — OLED I²C socket | PinSocket_1x04_P2.54mm (THT, 1.0 mm drill) | Standard 2.54 mm through-hole socket, hand-soldered. **Replaces** v1.0 Harwin M20-999 (finished 1.02 mm). |

### Why not SMT connectors, and why the tolerance concern is gone

The v1.0 open risk was the tight finished-hole tolerance of the Mill-Max and
Harwin parts (1.17 / 1.02 mm) versus JLCPCB standard PTH (+0.13/−0.08 mm). v2.0
uses standard 2.54 mm through-hole sockets drilled at **1.0 mm**, which sit
inside JLCPCB's standard capability — the tolerance concern is removed by the
part change, not by a special request to the fab.

Surface-mount 2.54 mm sockets were considered and rejected: this board is built
to have a DevKit and two radio modules pushed in and pulled out repeatedly, and
SMT sockets have far lower pull-out / insertion strength than through-hole ones.
The mechanically sound choice is through-hole sockets (owner-soldered), with the
passives left to JLCPCB SMT. Specific socket MPNs are the owner's sourcing
choice; any standard 2.54 mm female header fits the 1.0 mm land pattern.

### Plugged in, no soldering

ESP32-32U DevKit, two nRF24L01+ modules, the I²C OLED, and a USB-C cable + 5 V
USB-C power bank into the DevKit's own USB-C port.

**Not physically tested.** Connector fit, module clearances and insertion force
are review items until a board is built. See
[Verification-Report.md](Verification-Report.md) §5.
