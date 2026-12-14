# Vepando v2.1 fabrication and assembly review

**Review files, 1 December 2026.** The 55 × 69 mm, two-layer carrier supports concurrent reception on two socketed Ebyte E34-2G4H20D modules. All 25 soldered components fit on the front. Owner assembly consists of inserting the 38-pin ESP32-32U DevKit and both radios, mounting and plugging in the OLED, and attaching three antennas. Physical fit, hardware operation and JLCPCB job acceptance remain open.

[KiCad project](KiCad/Vepando-Carrier.kicad_pro) · [Gerbers and Excellon](JLCPCB-Review/Gerbers-and-Drills-Review.zip) · [assembly BOM](JLCPCB-Review/Assembly-BOM-Review.csv) · [placement file](JLCPCB-Review/Assembly-CPL-Review.csv) · [connector drawings and assembly decisions](Connector-Review.md) · [packet measurement procedure and software](../../RF-Measurement/v2.1/Packet-Measurement-Plan.md)

## Electrical and mechanical checks

| Check | Result |
| --- | --- |
| DevKit interface | Read the footprints and pads with KiCad MCP. The short and long socket centerlines are 25.40 mm apart between rows. Each row has 19 positions on 2.54 mm pitch, first to last 45.72 mm. The split preserves both complete male pin strips. Relative to the antenna end, row A connects positions 1/2/5/6/9/10/11/14/19 to 3V3/EN/GPIO34/GPIO35/GPIO25/GPIO26/GPIO27/GND/USB 5V. Row B connects positions 1/10/13/14 to GND/GPIO5/GPIO4/GPIO0. These agree with Espressif's reference pin table. Actual OT8921 USB-C clone dimensions and VBUS forwarding require a sample. [DevKit seller](https://www.otronic.nl/en/esp32-wroom-32u-devkitc-v4-usb-c-and-external-antenna-connector-ipex) · [Espressif pin tables](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) · [reference drawing](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf) |
| Concurrent receive paths | J6/J7 pins 1 and 2 strap M0/M1 low. Pin 3 holds the modem input idle high. Pin 4 connects to GPIO34 (A) or GPIO35 (B), with independent pull-ups. Pin 5 is unused, pin 6 is radio 3.3 V, pin 7 ground. The E34 contains its own modem controller. Both ESP32 UARTs can collect numbered application records concurrently. Pair with a compatible E34 sender. [Model and Nordic chipset](https://www.ebyte.com/product/21.html) · [PA/LNA family specification and model table](https://www.ebyte.com/Uploadfiles/Files/2024-10-12/202410121756518886.pdf) |
| Supply and OLED | USB-C on the DevKit is the only supply entry. U1 takes USB 5 V and supplies a separate radio rail. Both E34 receivers together draw about 43 mA nominal by the module data. Four 10 µF ceramics serve the regulator input, output and both radio sockets. J3 pins 1–4 are GND, DevKit 3V3, SDA/GPIO4, SCL/GPIO5. Check rail dips and startup with both receivers installed, actual regulator temperature and OLED cold boot. [Module electrical data](https://www.cdebyte.com/Uploadfiles/Files/2022-1-11/202211114184733.pdf) · [AP2112 data sheet](https://www.diodes.com/assets/Datasheets/AP2112.pdf) |
| Fit and retention | Front module bodies and SMA projections are drawn on User.Drawings, rear OLED on User.Comments. The nominal OLED board is 29.21 × 31.75 mm. The rear mount clears both radio socket footprints in plan. Check screw head and spacer height under populated modules, actual male pin depth, USB plug access, pigtail bend, antenna clearance, SMA supports and cable routing. Physical fit has not been tested. |

## Electrical rule check

KiCad CLI 10.0.6 schematic ERC returned zero errors and zero warnings. [ERC report](JLCPCB-Review/Electrical-Rule-Check.txt)

## Design rule check and schematic parity

KiCad CLI DRC with schematic parity returned zero violations, zero unconnected items and zero schematic parity issues. Both ground zones were filled before plotting. [DRC and parity report](JLCPCB-Review/Design-Rule-Check.txt)

## Fabrication files

KiCad exported nine Gerber layers, the job file and separate plated and unplated Excellon files. Matched all four exported outline segments to Edge.Cuts and all 22 plated vias and six unplated holes to the source by location and diameter within 0.001 mm. The unplated set contains four Ø2.70 mm OLED holes and two Ø1.60 mm unused DevKit pin clearances. ZIP integrity passed.

## Assembly population, position and polarity

Compared the schematic BOM export, KiCad position export and independent enumeration of footprints with SMD pads. All three contain exactly C1–C4, D1–D2, J1–J9, R1–R4, R7–R10, SW2 and U1. All 25 CPL centres match the front footprints in the Gerber coordinate frame. The corrected CPL translates native angles to supplier conventions for J1/J2, J6/J7 and U1. See the [placement checks and job acceptance criteria](JLCPCB-Review/Placement-Review.md). The 102 front paste flashes match pad centers. The rear paste layer has zero flashes. D1/D2 pad 1 is the grounded cathode and pad 2 the resistor-fed anode. U1 pads 1/2/3/4/5 are input, ground, enable, NC and output respectively. Confirm actual component pick orientation, especially diode cathodes, regulator pin 1, staggered sockets and JST cable-entry direction in JLCPCB's job preview.

## Measurement software

The isolated PlatformIO receiver with both UART inputs and OLED counters built successfully for ESP32. A pseudo-terminal test verified three binary sender records and their three log entries. A synthetic four-record run checked unique packets, duplicates, losses and the four A/B overlap categories. No RF, OLED or simultaneous reception measurements were performed on hardware. One-to-many delivery depends on the modem revision and has an explicit bench qualification in the measurement plan. The firmware archive was absent from this checkout during v2.1 work. New code resides under RF-Measurement/v2.1. No parts were ordered.

## Grip clearance and finish

J6 and J7 centerlines are at X = 10.7 and 44.3 mm. Subtracting the two half-widths of the 21 mm radio bodies gives 12.6 mm between their inner edges, a gain of 10.6 mm. Each module has a nominal 0.2 mm inset from its nearest side edge. J3 moved 3 mm toward the SMA end and SW2 moved to the center for actuator access. With power disconnected, grip one module by its outer edge and its inner edge near the socket, then lift vertically. Finger clearance depends on the user and fitted cables. Check the right-side plugged JST leads below the module and both antenna supports on the first article.

Specify black solder mask and white silkscreen at fabrication. The rear silkscreen includes the existing Vepando artwork and LeonardSEO. The board-holes view exposes the four OLED mounting bores and two unused DevKit-pin clearance bores. No drilling of socket contacts is needed.

## Placement silkscreen

The front silkscreen identifies the DevKit insertion area, USB-C direction and both radio positions. The rear frame marks the OLED outline, screen direction and J3 cable connection. KiCad DRC with schematic parity reported zero violations, unconnected items or parity differences. Compared the regenerated copper, paste, mask, board outline and drill files to the preceding review package after removing export metadata. Their geometry matched. The placement guide shows both board faces. [Placement guide](Assembly-Views/Placement-Guide.png)
