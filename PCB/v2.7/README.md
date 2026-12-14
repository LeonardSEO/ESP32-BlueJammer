# Vepando v2.7 — dual-channel receiver carrier

Production package for ten boards. The [verification report](Verification-Report.md) is the full Dutch record; this page is the ordering and assembly checklist.

![KiCad render of the carrier](Carrier-v2.7.png)

**Status 14 December 2026** — ERC 0/0, DRC 0 violations, EMC 91.0/100. The JLCPCB placement preview, a first-article build and measurements with two receiver modules are still open.

## Files

| Use | File |
|---|---|
| Bare board | [JLCPCB/Vepando-v2.7-Gerbers.zip](JLCPCB/Vepando-v2.7-Gerbers.zip) |
| Assembly, top side | [JLCPCB/Vepando-v2.7-BOM.csv](JLCPCB/Vepando-v2.7-BOM.csv) · [JLCPCB/Vepando-v2.7-CPL.csv](JLCPCB/Vepando-v2.7-CPL.csv) |
| Quantity check for ten | [JLCPCB/Ten-Board-Quantities.csv](JLCPCB/Ten-Board-Quantities.csv) |
| Housing | [Enclosure/Vepando-v2.7-behuizing.3mf](Enclosure/Vepando-v2.7-behuizing.3mf) · [STL](Enclosure/Vepando-v2.7-behuizing.stl) · [back cover](Enclosure/Vepando-v2.7-achterdeksel.stl) |
| Receiver test firmware | [Receiver/src/main.cpp](Receiver/src/main.cpp) |

Order 10 boards, 55 × 69 mm, 2 layers, 1.6 mm. BOM and CPL describe one board; the quantity list is only a checklist, never a multiplier. Upload the Gerber ZIP, not the outer project archive.

## Parts

26 placements in 13 order lines, no extra ICs. DevKit, modules, antennas, OLED, hardware and supply are sourced separately. The [BOM comparison](BOM-vergelijking.csv) has part numbers, alternatives, stock and pricing; v2.7 is 48 % cheaper to assemble than v2.6 and needs four fewer Extended lines.

## Assembly check

Check the preview in top view, USB-C left and the SMA direction down. Angles follow the KiCad export modulo 360°; JLCPCB may use a different zero.

1. **D1/D2 cathode** on the lower GND pad, at x 52.20 and y 9.95 / 17.95 mm from the top left. Use the cathode marking: the KENTO drawing calls the cathode pin 2, the KiCad symbol uses pad 1.
2. **SW1** points at the right edge. Confirm both locating pegs and whether the house wants a panel edge. **SW2** sits at x 27.50 / y 66.00 mm, long side horizontal. Check both contact pairs before power-up.
3. **J3 and J5** open to the right. Have the placement of the four tall SMD sockets and the pick-and-place clearance confirmed. The local KiCad models are simplified keep-out volumes; a generic preview model may look different.

## Enclosure and first build

The housing is 66.80 × 84.20 × 31.80 mm with extra MODE clearance. The USER channel of 3.4 mm sits at x 31.12 / y 71.52 mm in the cover's print orientation; use a blunt ~2 mm plastic pin, there is no loose button. Both STLs are closed single volumes, sliced together in Bambu Studio with the A1 profile, 0.2 mm nozzle, 0.10 mm layers, PLA, no supports — an estimated 39.88 g and 6 h 6 min.

Mount the OLED with the screen toward the window, check the standoffs and screw heads under the DevKit, then the carrier, then the 38-pin WROOM-32U in the outer rows with USB-C left. Verify module height, cable space, antenna clearance and free switch travel before closing.

## Receiver test

The optional PlatformIO project targets `esp32dev` with espressif32 6.11.0, 291,645 bytes flash and 22,024 bytes RAM; it has not run on hardware. It clocks both SPI buses at 4 MHz, verifies the register values and disables auto-acknowledgement.

1. Measure polarity and 3.3 V at TP1 against TP2 and at both sockets before modules go in. Power off, insert both modules unstressed, retest with the OLED on. Measure supply droop and ripple, then repeat cold start and reset with J6 fitted because of GPIO12.
2. Test with owned VEP22 packet sources. MODE low selects channel 76 on both radios; MODE high selects 76 on A and 40 on B. The payload is four little-endian 32-bit words: `0x56455032`, run, sequence, sequence XOR `0xA5A5A5A5`. Receivers run 1 Mbit/s with a two-byte CRC.
3. Compare counters on the OLED and on serial at 115200 baud at a low known packet rate. Swap the modules with power off. Check equal reception, channel separation and USER clearing both counters. D2 shows activity and blinks on a failed register check.
4. Counters count valid frames including repeats; they are not an absolute dBm measurement. Polling and display refresh can miss frames at a high rate. A loss run needs a known number of unique frames and separate sequence comparison.
