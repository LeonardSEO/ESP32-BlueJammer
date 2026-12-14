# Vepando ESP32-32U Carrier v2.0 — REVIEW CANDIDATE

**Hold fabrication.** Electrically complete and passing all software checks
(ERC 0 / DRC 0 / parity 0), but no physical connector, module, or enclosure fit
has been tested. See [Verification-Report.md](Verification-Report.md) for the
checks run and the open points.

A compact, ground-up 2-layer carrier that turns a plug-in **38-pin ESP32-32U
USB-C DevKit** into a dual-radio unit: **two nRF24L01+ modules** (one on HSPI,
one on VSPI), an I²C OLED, and a status LED. Power comes straight from the
DevKit's USB-C port (5 V bank → DevKit → 3.3 V rail). Board outline **46.1 ×
92.1 mm**, 1.6 mm FR-4, two 35 µm copper layers, GND pour both sides.

## Build model

- **JLCPCB SMT (front, 6 parts):** R1/R2/R3 (4.7 kΩ), C1/C2 (10 µF), D1 (blue LED).
- **Owner solders (THT 2.54 mm sockets):** J1/J2 (DevKit), J3/J4 (nRF24), J5 (OLED).
- **Owner plugs in:** DevKit, 2× nRF24L01+, OLED, USB-C cable + power bank.

The nRF24 modules on this carrier are the **product radios**. The separate
2.4 GHz measurement bench (two standalone nRF24 nodes, in
`../../RF-2.4GHz-Test-Bench/`) is kept physically and in software apart from this
carrier and from the `Firmware/` archive, as required.

## Files

| Path | What |
| --- | --- |
| `KiCad/` | Editable KiCad 10 source (schematic, board, project, local libs) |
| `JLCPCB-Review/JLCPCB-Gerbers-and-Drills-REVIEW.zip` | 9 Gerbers + PTH/NPTH Excellon + job |
| `JLCPCB-Review/JLCPCB-Assembly-BOM-REVIEW.csv` | 6 front SMD parts |
| `JLCPCB-Review/JLCPCB-Assembly-CPL-REVIEW.csv` | Placement for those 6 parts |
| `JLCPCB-Review/Finished-Hole-Reference-REVIEW.csv` | All holes, standard PTH tolerance |
| `review-preview/` | Rendered top/bottom board images |

All production files are suffixed `REVIEW` and must not be fabricated until the
open points in the verification note are closed.
