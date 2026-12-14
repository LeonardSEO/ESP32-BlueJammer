# Vepando v2.3 ten-board assembly review

2 December 2026. Use the Gerber ZIP at the PCB upload step. Upload the BOM and CPL separately at the assembly step. Select top-side assembly, black solder mask and white silkscreen. All three files in [JLCPCB-Review](JLCPCB-Review/) belong to v2.3. The land patterns changed from v2.2.

## ESP32 socket cost and availability

| Candidate | JLCPCB availability at check | Decision |
|---|---:|---|
| Hong Cheng HC-PM254-8.5H-2x19PS, C22436165 | 625 | Selected for J8 and J9. At 20 pieces, USD 0.3988 each, USD 7.98 total before assembly fees. Extended SMT part. |
| HCTL PM254-2-19-S-8.5, C3975164 | 100 | USD 0.6122 each at 20. The manufacturer's 1.02 × 3.40 mm lands differ from the selected footprint. |
| Sullins NPTC121KFXC-RC, C3319256 | 0 | Single-row 12-position candidate unavailable. |
| Samtec SSM-112-L-SV, C5274946 | 14 in the supplied quote | The earlier quote required 20 and showed six short. |

The two full-length sockets replace both pairs of Samtec strips. The earlier ten-board quote showed USD 64.104 for J8/J9 and USD 27.210 for J1/J2. The difference is USD 83.34 for the ESP32 sockets over ten boards. Assembly, feeder, shipping and tax charges are excluded. All 15 BOM lines had sufficient public catalog stock for the nominal 270 placements. JLCPCB calculates attrition and confirms allocation and placement when it reviews the actual job. [Hong Cheng part](https://jlcpcb.com/partdetail/HongCheng-HC_PM254_8_5H2x19PS/C22436165) · [HCTL alternative](https://jlcpcb.com/partdetail/HCTL-PM254_2_19_S_85/C3975164) · [Ten-board stock check](Ten-Board-Stock-Check.csv)

## ESP32 fit

Each socket has two rows of 19. Insert the DevKit into the two outer rows, with USB-C facing left. The inward-facing rows are electrically unused. The outer contact rows lie at Y = 4.00 and 29.40 mm. Their 25.40 mm spacing, 2.54 mm pitch and 45.72 mm first-to-last pin span agree with Espressif's DevKitC V4 drawing. All 38 mating positions were checked by physical position against the preceding schematic and board, including unused pins. KiCad MCP read back 38 front SMD pads per socket from the delivered project. The carrier remains 55 × 69 mm. [Espressif mechanical drawing](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf) · [Target OT8921 USB-C DevKit](https://www.otronic.nl/en/esp32-wroom-32u-devkitc-v4-usb-c-and-external-antenna-connector-ipex)

The Hong Cheng land pattern uses 1.02 × 2.50 mm pads at 2.54 mm pitch. The land rows lie 5.50 mm apart, with 8.00 mm overall toe span. Nominal socket length is 48.76 mm, width 5.00 mm and mounted height 8.90 mm, 1.53 mm taller than the previous 7.37 mm socket. R1 moved 3 mm to clear the new socket. [Manufacturer drawing](ESP32-Socket-Drawing.pdf) · [Supplier package image](https://www.lcsc.com/product-image/C22436165.html)

## Verification

- KiCad ERC found zero errors and zero warnings. Board DRC with zone refill and schematic parity found zero violations, zero unconnected pads and zero footprint errors. [ERC](JLCPCB-Review/Electrical-Rule-Check.txt) · [DRC](JLCPCB-Review/Design-Rule-Check.txt)
- The BOM and CPL contain the same 27 populated front-SMD designators in 15 part groups. Both new sockets have 180° CPL rotation. The supplier land centers overlay the corresponding PCB lands for all 188 front paste positions. No rear paste placements. [Placement proof](JLCPCB-Review/Top-Placement-Proof.svg)
- The fabrication ZIP contains both copper layers, solder masks, silkscreens, paste layers, board outline, job file and separate plated and non-plated drill files. The outline measures 55 × 69 mm. Drills include four 2.70 mm OLED holes and 51 plated 0.30 mm vias. The sockets mount on surface lands. Both plotted silkscreens were viewed, including the front row instruction and the rear credit. [Silkscreen proof](JLCPCB-Review/Silkscreen-Review.svg)

## Open before production

Physical fit has not been tested. The Espressif reference establishes the pin grid. The exact OT8921 USB-C variant still requires a dry fit for post cross-section, usable insertion depth, retention, underside clearance and USB plug access. The Hong Cheng solder-tail dimensions do not specify an allowable male post. On a first article, verify continuity to 3V3 and ground with USB disconnected. The assembly viewer uses representative module bodies. Confirm the new job shows two copper layers and that JLCPCB's placement preview aligns both long sockets with the new land patterns. No order has been placed. [Owner assembly](Owner-Assembly.md)
