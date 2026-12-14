<div align="center">

# ESP32-BlueJammer

**A 2.4 GHz jammer you can actually build.** Two nRF24L01+ PA/LNA modules, an ESP32, a real PCB and a printable case.

[![PCB v2.7](https://img.shields.io/badge/PCB-v2.7-1f7a6b?style=flat-square)](PCB/v2.7/README.md)
[![MCU](https://img.shields.io/badge/MCU-ESP32--WROOM--32U-111111?style=flat-square)](PCB/v2.7/Verification-Report.md)
[![Radio](https://img.shields.io/badge/radio-2%C3%97%20nRF24L01%2B-1f7a6b?style=flat-square)](PCB/v2.7/JLCPCB/Vepando-v2.7-BOM.csv)
[![KiCad 10](https://img.shields.io/badge/KiCad-10.0-2b579a?style=flat-square&logo=kicad&logoColor=white)](PCB/v2.7/KiCad/Vepando-Carrier.kicad_pcb)
[![License](https://img.shields.io/badge/license-FUCK%20A%20LICENSE-e8590c?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/status-fabrication%20ready%20%C2%B7%20build%20pending-f0a020?style=flat-square)](#status)

<a href="PCB/v2.7/README.md"><img src="docs/images/hero.webp" alt="Vepando v2.7 carrier with two nRF24 sockets and an ESP32 passthrough" width="100%"></a>

*Vepando v2.7 — 55 × 69 mm, two independent nRF24L01+ sockets, ESP32-32U passthrough, OLED and controls.*

</div>

---

## What it is

Two nRF24L01+ transceivers driven by an ESP32 flood the 2.4 GHz band with noise and junk packets. Bluetooth Classic, BLE, 2.4 GHz WiFi, wireless peripherals, RC gear and drone links all share that band, so anything in range that depends on it starts to stutter, drop out or refuse to connect.

This repository is the **hardware**: a fabricable carrier with module sockets, an OLED header, mode and user buttons, status LEDs, a boot/reset header, test pads and a printable enclosure. Firmware binaries are included, and the board runs the well-known upstream firmware unmodified.

| Specification | Value |
|---|---|
| **Band** | 2.400 – 2.525 GHz (nRF24 channels 1–125) |
| **Radio** | 2 × nRF24L01+ PA/LNA, one per SPI bus |
| **Host** | 38-pin ESP32-WROOM-32U / 32 DevKitC, outer rows only |
| **Board** | 55 × 69 mm, 2 layers, 1.6 mm, HASL, 26 SMD placements |
| **Power** | 5 V USB-C into the DevKit, 3.3 V from its regulator |
| **Interface** | 0.96″ I²C OLED, MODE, USER, STATUS LED, TP1/TP2 |
| **Assembly** | JLCPCB top-side SMD, 13 order lines, no extra ICs |

> [!IMPORTANT]
> Jamming is regulated. In most of the EU you may transmit on 2.4 GHz at low power without a licence, but you are interfering with spectrum you do not own. Treat the range figures as indicative, measured on your modules and antennas.

---

## How it works

The ESP32 never transmits on 2.4 GHz itself. It only clocks the two radios, each on its own SPI bus:

| | HSPI (J6) | VSPI (J7) |
|---|---|---|
| CE | GPIO16 | GPIO22 |
| CSN | GPIO15 | GPIO21 |
| SCK | GPIO14 | GPIO18 |
| MOSI | GPIO13 | GPIO23 |
| MISO | GPIO12 | GPIO19 |

Every firmware build parks the radios in continuous transmit on a channel list and steps through it fast enough that a hopping Bluetooth or WiFi link finds no usable slot. Sweeping, dwell time and channel width are what the variants change — see [firmware variants](#firmware-variants).

GPIO16 is required for HSPI CE, so **the WROVER variant does not fit** (it reallocates that pin). Use a plain WROOM-32U/32 board. The DevKit plugs into the passthrough headers with USB-C to the left, and its own USB-C carries power and the data link for flashing.

> [!NOTE]
> Two radios close together need clean 3.3 V. J6/J7 sit on a short, wide supply pair with local decoupling for exactly that reason. If a module browns out or resets, suspect the DevKit regulator or a bad USB cable before the firmware.

---

## Order the board

Gerbers, BOM and CPL are in [PCB/v2.7](PCB/v2.7/) and are meant for JLCPCB as-is.

1. Upload [`JLCPCB/Vepando-v2.7-Gerbers.zip`](PCB/v2.7/JLCPCB/Vepando-v2.7-Gerbers.zip) — 2 layers, 1.6 mm, 55 × 69 mm.
2. Set the quantity to ten. The [quantity list](PCB/v2.7/JLCPCB/Ten-Board-Quantities.csv) is a checklist for ten boards, **not** a second multiplier.
3. Enable top-side assembly and upload [`Vepando-v2.7-BOM.csv`](PCB/v2.7/JLCPCB/Vepando-v2.7-BOM.csv) and [`Vepando-v2.7-CPL.csv`](PCB/v2.7/JLCPCB/Vepando-v2.7-CPL.csv).
4. Check the placement preview against the [assembly notes](PCB/v2.7/README.md#assembly-check) — LED polarity, switch orientation, tall sockets.

The DevKit, the two nRF24 modules, antennas, OLED with cable, M3 hardware, USB-C supply and any power bank are yours to source. The [BOM comparison](PCB/v2.7/BOM-vergelijking.csv) lists exact part numbers, alternatives, stock and cost — v2.7 cut the assembled part cost by 48 % against v2.6.

---

## Print the case

The enclosure is sized around the assembled stack, with room for the MODE switch and a channel for the USER pin.

- [Housing STL](PCB/v2.7/Enclosure/Vepando-v2.7-behuizing.stl) · [Back cover STL](PCB/v2.7/Enclosure/Vepando-v2.7-achterdeksel.stl)
- [Bambu Studio project](PCB/v2.7/Enclosure/Vepando-v2.7-behuizing.3mf) — A1 profile, 0.2 mm nozzle, 0.10 mm layers, PLA, no supports

Print the front shell first and test-fit the OLED facing out through the window before you mount anything. A blunt ~2 mm plastic pin goes in the USER channel; there is no loose button in the guide.

---

## Flash the firmware

Powering the board starts jamming immediately. There is no start button.

### Web flasher

[**esp32-bluejammerflasher.pages.dev**](https://esp32-bluejammerflasher.pages.dev/) — pick a variant, connect the DevKit over a USB-C data cable, flash. Chrome or Edge only.

### Manual

~~~bash
esptool.py --chip esp32 --baud 921600 write_flash \
  0x1000  Firmware/Bootloader/RF_Test.bootloader.bin \
  0x8000  Firmware/Bootloader/RF_Test.partitions.bin \
  0x10000 Firmware/Generic/RF_Test_Broadband.ino.bin
~~~

Hold BOOT while resetting if the port does not appear; install the CP210x driver if the DevKit stays unrecognised. Do not flash while the radios are fed from anything but the DevKit.

### Firmware variants

Every `.bin` below exists twice: [Generic](Firmware/Generic/) for a bare board, [OLED](Firmware/OLED/) to drive the display. The banner strings inside the binaries are the source of this table.

| File | Firmware banner | Covers |
|---|---|---|
| `RF_Test_Wideband.ino.bin` | `Bluetooth_80_CH` | Bluetooth Classic, channels 2–80 |
| `RF_Test_Narrowband.ino.bin` | `BluetoothLowEnergy_40_CH` | BLE, channels 0–40 |
| `RF_Test_Dualband.ino.bin` | `Bluetooth-BluetoothLowEnergy_40-80_CH` | Bluetooth Classic and BLE |
| `RF_Test_Broadband.ino.bin` | `Bluetooth-WiFi_14-80_CH` | Bluetooth Classic and all 14 WiFi channels |
| `RF_Test_WideChannel.ino.bin` | `WiFI_14_CH` | WiFi, 14 channels |
| `RF_Test_FineChannel.ino.bin` | `2.4GHzRemoteControl(Drones etc.)_1-125_CH` | Whole band 2401–2525 MHz, finest step |
| `RF_Test_MultiMode.ino.bin` | `Combo-Channel-Select` | All four sets, switched with BOOT/USER |
| `RF_Test_MultiMode_Official.ino.bin` | `Official-Combo-Channel` | Same, unmodified upstream build |

In the multi-mode build each press steps Bluetooth → BLE → WiFi → RC; the status LED blinks 1–4 accordingly and the OLED names the state. The [Flipper Zero build](Firmware/FlipperZero_Firmware/) targets the ZeroWave board, not this carrier.

---

## Pinout

| Socket | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| J6 (HSPI) | GND | 3V3 | CE 16 | CSN 15 | SCK 14 | MOSI 13 | MISO 12 | IRQ open |
| J7 (VSPI) | GND | 3V3 | CE 22 | CSN 21 | SCK 18 | MOSI 23 | MISO 19 | IRQ open |

Pin 1 is the square pad next to the `1 GND` silk. J3 is the OLED (SDA GPIO4, SCL GPIO5), J5 the RESET/BOOT breakout, MODE is GPIO26, USER is GPIO25, D2 is GPIO27. TP1/TP2 are 3.3 V and GND probe pads between the radios. The full 140-pin cross-check is in [Pinout-controle.csv](PCB/v2.7/Pinout-controle.csv).

<img src="docs/images/board-front.webp" alt="Top of the v2.7 carrier" width="49%"> <img src="docs/images/board-back.webp" alt="Bottom of the v2.7 carrier" width="49%">

---

## Status

Revision 2.7 is digitally verified, not yet physically built.

- ERC: 0 errors, 0 warnings · DRC: 0 violations, 0 unrouted nets
- EMC review: 91.0/100, 0 errors, 4 accepted connector notices
- Gerbers: 9 copper layers plus 2 Excellon files, 79 plated and 6 unplated holes audited
- Open: JLCPCB placement preview, first-article assembly, RF range and packet-loss runs

The [verification report](PCB/v2.7/Verification-Report.md) documents every check, the accepted warnings and what is still unmeasured. The [test bench plan](RF-2.4GHz-Test-Bench/RF-2.4GHz-Measurement-Plan.md) and [receiver tooling](RF-Measurement/) cover the measurement side; both need a known packet source and an owned reference link.

> [!WARNING]
> Continuity-test TP1/TP2 and both sockets on the first assembled board before a module goes in. Losing the 3.3 V rail through a reversed module is the expensive failure mode.

---

## Repository map

| Path | Contents |
|---|---|
| [PCB/v2.7](PCB/v2.7/) | Current design: KiCad, Gerbers, BOM, CPL, enclosure, report |
| [PCB/v1.0-rc1 … v2.6](PCB/) | Earlier revisions and their review packages |
| [Firmware](Firmware/) | Upstream firmware binaries, bootloader and partitions |
| [docs/images](docs/images/) | Renders used in this README |
| [RF-Measurement](RF-Measurement/) | Packet receivers and log tooling |
| [RF-2.4GHz-Test-Bench](RF-2.4GHz-Test-Bench/) | Measurement plan and run log template |
| [carrier-prototype-stl-module-layout](carrier-prototype-stl-module-layout/) | Enclosure development sources |
| [Cleanup-Review.md](Cleanup-Review.md) | What was removed from the original import, and why |

Short history: v2.2 added plug-in module sockets, v2.4 moved MODE on-board, v2.6 gave each radio its own SPI bus, v2.7 replaced both switches with reachable parts, added the test pads, fixed return paths and halved the assembly cost. Every folder carries its own verification report.

---

## Attribution

The design derives from [ESP32-BlueJammer](https://github.com/EmenstaNougat/ESP32-BlueJammer) by **EmenstaNougat** — the firmware is upstream work and the pinout follows the original. PCB layout, enclosure and documentation are by **Leonard van Hemert** ([LeonardSEO](https://github.com/LeonardSEO)), with AI credits to wvthoog. See [Attribution.md](PCB/v1.0-rc1/Attribution.md) for the chain back to the upstream board files.

## License

[FUCK A LICENSE](LICENSE) — take it, build it, sell it, just do not call a lawyer.
