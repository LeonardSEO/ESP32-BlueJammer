# Vepando ESP32-32U Carrier v2.0 — Verification note

**Status: REVIEW CANDIDATE. Do not fabricate yet.** The electrical design, the
board, and the fabrication files are internally consistent and pass every
software check listed below. No physical connector, module, or enclosure fit has
been tested. Production files are labelled `REVIEW` until the open points are
closed.

This is a **ground-up v2.0**, not an edit of v1.0-rc1. The carrier now actively
wires **two nRF24L01+ modules** (HSPI + VSPI), the I²C OLED, and a status LED to
a plug-in 38-pin ESP32-32U USB-C DevKit, powered directly from the DevKit's
USB-C port. All SMD parts are on the front and are the only parts JLCPCB places.

Tooling: KiCad 10.0.6 (`kicad-cli`, `pcbnew` 10.0.6). Board authored and routed
programmatically; every result below is reproduced from the saved source files.

---

## 1. What was actually checked (and the result)

| Check | Tool | Result |
| --- | --- | --- |
| Schematic ERC | `kicad-cli sch erc`, all severities | **0 violations** |
| Schematic → netlist parity vs design spec | netlist diff of all 16 signal/power nets | **Exact match**, pin-for-pin |
| Board DRC (default rules) | `kicad-cli pcb drc`, all severities | **0 violations, 0 unconnected items** |
| Board ↔ schematic parity | `kicad-cli pcb drc --schematic-parity` | **0 parity issues** |
| Independent structure check | kicad-happy `analyze_pcb.py` | 15 footprints, **6 SMD (all front)**, 5 THT sockets, 11 vias, 2 GND zones, routing complete |
| Gerber/drill package | kicad-happy `analyze_gerbers.py` | 9/9 layers present, PTH + NPTH drill present, outline closed, **complete** |
| BOM/CPL vs real SMD population | field compare | **Only** R1,R2,R3,C1,C2,D1 — matches the 6 placed SMD parts |
| DevKit pin order + row spacing | Espressif DevKitC reference + v1.0 net cross-check | Confirmed on paper (see §4) |
| Firmware archive | my edits | **I did not touch `Firmware/`.** ⚠️ But the directory, present at my session start, is **no longer in the workspace** — see §7. |

The one gerber-analyzer warning (GR-004, "F paste 12 flashes vs 81 copper") is a
**false positive for a mixed board**: paste is correctly present only on the 6
SMD pads (6 × 2 = 12), and the through-hole socket pads correctly carry no paste.

---

## 2. Net list as built (verified against the owner's pinout tables)

ESP32 physical pins use the standard 38-pin DevKitC order (left header **J1**,
right header **J2**, pin 1 at the same edge, 2.54 mm pitch, 25.40 mm between
rows).

| Function | Net | ESP32 GPIO → DevKit pin | nRF24 / peripheral |
| --- | --- | --- | --- |
| HSPI SCK | `HSPI_SCK` | GPIO14 → J1.12 | J3.5 |
| HSPI MISO | `HSPI_MISO` | GPIO12 → J1.13 | J3.7 |
| HSPI MOSI | `HSPI_MOSI` | GPIO13 → J1.15 | J3.6 |
| HSPI CE | `HSPI_CE` | GPIO16 → J2.12 | J3.3 |
| HSPI CSN | `HSPI_CSN` | GPIO15 → J2.16 | J3.4 |
| VSPI CE | `VSPI_CE` | GPIO22 → J2.3 | J4.3 |
| VSPI CSN | `VSPI_CSN` | GPIO21 → J2.6 | J4.4 |
| VSPI SCK | `VSPI_SCK` | GPIO18 → J2.9 | J4.5 |
| VSPI MOSI | `VSPI_MOSI` | GPIO23 → J2.2 | J4.6 |
| VSPI MISO | `VSPI_MISO` | GPIO19 → J2.8 | J4.7 |
| I²C SCL | `OLED_SCL` | GPIO5 → J2.10 | J5.3 + R3 pull-up |
| I²C SDA | `OLED_SDA` | GPIO4 → J2.13 | J5.4 + R2 pull-up |
| Status LED | `STATUS_IO27` | GPIO27 → J1.11 | R1 → D1 → GND |
| 3V3 rail | `V3V3` | J1.1 | nRF24 VCC (J3.2/J4.2), OLED (J5.1), caps, pull-ups |
| GND | `GND` | J1.14, J2.1, J2.7 | all module GND, pour both layers |

Each nRF24 socket is a 2×4 (`Conn_02x04_Odd_Even`): 1=GND, 2=VCC, 3=CE, 4=CSN,
5=SCK, 6=MOSI, 7=MISO, **8=IRQ (not connected)** — matching the owner's tables,
which leave IRQ blank (firmware must poll, not use IRQ). Each module has its own
10 µF decoupling cap (C1 = HSPI, C2 = VSPI). OLED header J5: 1=3V3, 2=GND,
3=SCL, 4=SDA.

---

## 3. What JLCPCB places vs. what the owner solders / plugs in

**JLCPCB SMT assembly — front side, 6 parts (the entire BOM/CPL):**

| Ref | Value | Footprint | LCSC | JLCPCB library |
| --- | --- | --- | --- | --- |
| R1, R2, R3 | 4.7 kΩ 0805 1% | R_0805_2012Metric | C60816 | Extended |
| C1, C2 | 10 µF 0805 25 V X5R | C_0805_2012Metric | C15850 | **Basic** |
| D1 | Blue LED 0805 | LED_0805_2012Metric | C2293 | Extended |

**Owner hand-solders (through-hole 2.54 mm sockets):** J1, J2 (ESP32 DevKit
1×19 sockets), J3, J4 (nRF24 2×04 sockets), J5 (OLED 1×04 socket).

**Owner plugs in / connects (no soldering):** the ESP32-32U DevKit, two
nRF24L01+ modules, the I²C OLED, and a USB-C cable + 5 V USB-C power bank into
the DevKit's own USB-C port.

### Why the Mill-Max / Harwin parts were dropped (task 2)

v1.0 used Mill-Max 834 precision sockets (J1/J2, finished hole 1.17 ± 0.05 mm)
and Harwin M20-999 headers (0.97–1.07 mm) — tolerances tighter than JLCPCB's
standard PTH (+0.13/−0.08 mm), which was v1.0's main open risk.

v2.0 replaces them with **standard 2.54 mm through-hole pin sockets** drilled at
**1.0 mm** (finished ≈ 0.9 mm), well inside JLCPCB's standard PTH capability, so
the tight-tolerance risk is **removed by part choice**. SMT 2.54 mm sockets were
considered and **rejected**: a surface-mount socket has far lower pull-out /
insertion strength than a through-hole socket, and this board exists to have a
DevKit and two radio modules repeatedly pushed in and out. Through-hole sockets,
hand-soldered by the owner, are the mechanically correct choice; the surface-
mount work (passives) is what JLCPCB places. Exact socket MPNs are left to the
owner (any standard 2.54 mm machined or stamped female header fits the 1.0 mm
footprint); this is a sourcing choice, not an electrical one.

---

## 4. DevKit pin order and row spacing (confirmed on paper)

The GPIO→pin mapping was confirmed three ways: (a) the Espressif ESP32-DevKitC
header table (left: 3V3, EN, 36, 39, 34, 35, 32, 33, 25, 26, 27, 14, 12, GND,
13, …; right: GND, 23, 22, 1, 3, 21, GND, 19, 18, 5, 17, 16, 4, 0, 2, 15, …);
(b) the v1.0-rc1 net names, which encode the same order (J1.1=3V3, J1.2=EN,
J1.9/10/11=GPIO25/26/27, J1.14=GND, J2.14=GPIO0); (c) a web cross-check of the
right-column order. Row spacing is the DevKitC standard **25.40 mm** (1 inch),
19 pins per row at 2.54 mm. **This is a datasheet/geometry confirmation, not a
physical fit test** — see open points.

---

## 5. Open points (must be closed before fabrication)

1. **Physical fit is untested.** No DevKit, nRF24 module, OLED, cable, or
   enclosure has been fitted. Confirm: the 38-pin DevKit seats in J1/J2 at
   25.40 mm row spacing; the two nRF24 modules clear each other, the DevKit, and
   their antennas in 3D (modules are ~15.5 × 29 mm and stand tall — J3/J4 are
   placed above the DevKit, J5 below it, but 3D collisions are not verified); the
   OLED and USB-C cable fit. The enclosure comes later, as agreed.
2. **Status-LED current.** R1 = 4.7 kΩ is kept **as given in the owner table**,
   but from a 3.3 V GPIO into a Vf ≈ 3.1 V blue LED this is ≈ 40 µA — the LED
   will be very faint. For a visibly lit indicator, change R1 to ~330–470 Ω.
   Flagged, not changed.
3. **LED polarity / part rotation.** D1 pad 1 = cathode in the KiCad footprint.
   Confirm D1 polarity and all rotations (R2/R3 are at 90°) in the JLCPCB
   placement preview before assembly.
4. **Part availability.** C60816, C15850 and C2293 are current candidates;
   confirm stock and library type at order time. Blue LEDs are not a JLCPCB
   Basic category, so D1 (C2293) is an Extended part (setup fee).
5. **nRF24 IRQ unused.** IRQ (pin 8) is intentionally left open per the owner
   tables; firmware must use polled RX, not interrupt-driven.
6. **nRF24 socket orientation.** The 2×4 socket pin-1 must match each module's
   pin-1 when plugged — verify against the physical module before first power.
7. **GND thermal relief.** GND pads use solid (full) zone connection for
   guaranteed connectivity; for easier hand-soldering of the through-hole GND
   pins, thermal-relief spokes could be re-enabled in a later spin.

---

## 6. Files in this revision

- `KiCad/Vepando-Carrier.kicad_sch`, `.kicad_pcb`, `.kicad_pro` — editable source.
- `KiCad/CarrierLocal.pretty`, `CarrierLocal.3dshapes`, `fp-lib-table` — local libs.
- `JLCPCB-Review/JLCPCB-Gerbers-and-Drills-REVIEW.zip` — 9 Gerber layers + PTH/NPTH Excellon + job file.
- `JLCPCB-Review/JLCPCB-Assembly-BOM-REVIEW.csv` — 6 front SMD parts only.
- `JLCPCB-Review/JLCPCB-Assembly-CPL-REVIEW.csv` — placement for the same 6 parts.
- `JLCPCB-Review/Finished-Hole-Reference-REVIEW.csv` — all 62 holes, standard-tolerance note.
- `review-preview/v2-top.png`, `v2-bottom.png` — rendered board views.

---

## 7. ⚠️ Firmware archive missing (data-loss alert)

At the start of this work the project contained `Firmware/` with 20 `.bin`
files (`OLED/`, `Bootloader/`, `Official/`, `Generic/`, `FlipperZero_Firmware/`).
**I did not read, move, delete, or otherwise touch that directory.** By the end
of this work it was gone: not in the project, not in `~/.Trash`, not elsewhere on
disk, and there is no git history to restore it from.

While I was working, another process was active in this same folder: a `.kilo`
agent manager, plus `RF-Measurement/` and `PCB/v2.1/` trees that appeared
mid-session (timestamps 23:02–23:16) and were not created by me. A concurrent
session overlapping on this directory is the most likely cause. I left those
other-session files alone.

**Action for the owner:** recover `Firmware/` from your own backup (Time Machine,
cloud, or the original source), and avoid running two agents in the same working
directory at once. The "byte-for-byte intact" firmware constraint cannot be
confirmed by me because the files are no longer present to verify.

