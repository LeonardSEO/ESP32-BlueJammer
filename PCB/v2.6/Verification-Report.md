# Vepando v2.6 dual-radio receiver

v2.6 uses the v2.4 carrier layout and routes the two nRF24L01+ sockets directly to the ESP32 DevKit. The 55 × 69 mm, two-layer carrier retains both radio sockets, both ESP32 sockets, the MODE slide switch, the BOOT/RESET connector, the USER button and the OLED connector and mounting holes. The carrier has zero populated ICs.

## Pinout

| Radio contact | Signal | J6 and HSPI | J7 and VSPI |
| --- | --- | --- | --- |
| 1 | GND | Ground | Ground |
| 2 | VCC | DevKit 3.3 V | DevKit 3.3 V |
| 3 | CE | GPIO16, J9 pad 24 | GPIO22, J9 pad 6 |
| 4 | CSN | GPIO15, J9 pad 32 | GPIO21, J9 pad 12 |
| 5 | SCK | GPIO14, J8 pad 23 | GPIO18, J9 pad 18 |
| 6 | MOSI | GPIO13, J8 pad 29 | GPIO23, J9 pad 4 |
| 7 | MISO | GPIO12, J8 pad 25 | GPIO19, J9 pad 16 |
| 8 | IRQ | Unconnected | Unconnected |

The ESP32 header positions follow the 38-pin WROOM DevKitC layout. J8 uses the outer odd-numbered pads and J9 uses the outer even-numbered pads. [Espressif DevKitC header tables](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html#header-block)

| Function | Connection |
| --- | --- |
| Status LED D2 | GPIO27 through R2, 4.7 kΩ |
| OLED SCL | GPIO5 to J3 pin 4 |
| OLED SDA | GPIO4 to J3 pin 3 |
| MODE SW1 | GPIO26 goes low toward J5 and high toward J3 |

R9 and R10 pull CSN high and R11 and R12 pull CE low during ESP32 reset. R13 biases GPIO12 low for the intended 3.3 V flash configuration. These resistors are shunt connections on the direct signal nets. [Espressif GPIO12 boot strap](https://docs.espressif.com/projects/esptool/en/latest/esp32/advanced-topics/boot-mode-selection.html)

## Power and first article

Power the DevKit from its USB-C port. An external regulated 5 V USB-C power bank is the optional battery configuration and uses the same carrier assembly. The DevKit supplies both radios and the OLED from its 3.3 V rail. The two radio sockets have bulk and local bypass capacitors.

1. With power off, fit the 38-pin ESP32-WROOM-32U DevKit in the two outer rows with USB-C to the left. Align each radio's ground contact with the pin 1 mark at the right side of its socket. Check pin engagement, clearance under the radios and support at the SMA connectors.
2. Check both radio socket supply voltages and polarity before fitting the radios. With both radios receiving and the OLED on, verify 3.3 V under load and check that the ESP32 boots and resets reliably, including with J6 installed. Regulator headroom on the selected DevKit remains to be measured.
3. Use ESP32 firmware that initializes both SPI buses and polls the two receive FIFOs. Configure both radios for RX, disable automatic acknowledgements for passive capture and verify both channels with known test signals. Dual-SPI firmware and receive behavior on physical hardware remain unverified. [Nordic nRF24L01+ product specification](https://docs-be.nordicsemi.com/bundle/nRF24L01P_PS_v1.0/raw/resource/enus/nRF24L01P_PS_v1.0.pdf)

## ERC

KiCad 10.0.6 reported zero errors and zero warnings. [Electrical rule check](JLCPCB/Electrical-Rule-Check.txt)

## DRC

KiCad 10.0.6 reported zero DRC violations, unconnected items or schematic parity issues with zones refilled and the v2.4 rule settings. The schematic netlist and board pad assignments were also compared against all ten radio connections and the LED, OLED and MODE signals. [Design rule check](JLCPCB/Design-Rule-Check.txt)

## Ten-board fabrication files

Use the Gerber ZIP at the PCB step and the BOM and CPL at the assembly step. Select **10 boards** with **top-side assembly**. The BOM and CPL each describe one board. The quantity sheet totals 260 placements across 13 part groups for ten boards, before any supplier attrition. JLCPCB placement approval and parts allocation remain pending. [JLCPCB KiCad export guide](https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad)

- [Gerbers and Excellon drills](JLCPCB/Vepando-v2.6-Gerbers.zip)
- [Assembly BOM](JLCPCB/Vepando-v2.6-BOM.csv)
- [Assembly CPL](JLCPCB/Vepando-v2.6-CPL.csv)
- [Ten-board quantities](JLCPCB/Ten-Board-Quantities.csv)

The BOM, CPL and board matched all 26 front-side placements. The Gerber audit matched the board outline, 150 front paste flashes, 60 plated via drills and six non-plated holes. The latter include four OLED mounting holes and two MODE switch locating holes. The sockets, switch and polarized parts retain their v2.4 placements and supplier rotations.
