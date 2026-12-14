# Vepando v2.2 manufacturing review

Review package prepared 2 December 2026. Target finish is black solder mask and white silkscreen on both faces. Select these colours in the fabrication options. Select front-side SMT assembly. The outer archive contains the Gerber and drill upload ZIP, the assembly BOM and CPL, and reference material.

## Radio pinout

J6 and J7 each receive a downward-facing 2×4 male header at 2.54 mm pitch. Both sockets use the same orientation. Viewed from above with the DevKit USB-C pointing left and the radio SMA ends pointing down, each set of mating contacts reads as follows.

| Row across the carrier, left to right | Left | | | Right |
| --- | --- | --- | --- | --- |
| Toward DevKit | 7 MISO | 5 SCK | 3 CE | **1 GND** |
| Toward SMA | 8 IRQ | 6 MOSI | 4 CSN | **2 +3.3 V** |

Netlist and PCB agree on both eight-pad sets. IRQ has a physical contact with an intentional no-connect on the carrier. Each receiver polls its own FIFO. The input-only UARTs on the ESP32 use GPIO34 and GPIO35. The two WCH controllers each need the supplied receiver image.

## Socket and module fit

The supplied module drawing specifies a 40.8 × 15.3 mm PCB, ±0.5 mm dimensional tolerance. J6 and J7 are 29.8 mm apart, giving 14.5 mm nominal space between parallel PCB edges. The carrier measures 55 × 69 mm. The outline estimate places the SMA end of each module PCB about 6 mm beyond the carrier, before antenna hardware. The drawing omits the longitudinal setback of the mating header. The model assumes 2.0 mm to the nearest contact centre. Grip space is a planar PCB-to-PCB distance. Actual finger access, seated height, screw clearance, SMA projection and support height require a dry fit. [Module drawing](Module-Reference.png)

The HCTL PM254-2-04-S-8.5 is a vertical dual-row SMT socket with an 8.5 mm body. The footprint uses eight 1.02 × 3.40 mm lands with a 2.20 mm inside gap. JLCPCB lists C3975149 for the sockets and C5187096 for the two WCH controllers. Check stock against the actual quantity and acceptance of all four ESP32 strips, especially the C5274946 long strips, in the new job. Catalog placement and controller programming are separate services. [HCTL drawing](https://datasheet.lcsc.com/datasheet/pdf/8a5848f0e78eddf07779d8c5f4dc1dba.pdf) · [JLCPCB socket](https://jlcpcb.com/partdetail/HCTL-PM254_2_04_S_85/C3975149) · [WCH drawing and pinout](https://datasheet.lcsc.com/datasheet/pdf/0ee0c77ddc50063d144978a55793d7fa.pdf) · [JLCPCB controller](https://jlcpcb.com/partdetail/WCH_Jiangsu_Qin_Heng-CH32V003F4P6/C5187096)

The retained OT8921 interface has 19 positions per side on a 2.54 mm pitch and 25.40 mm row spacing. Positions 1–6 and 8–19 on each row engage the Samtec strips. The unused seventh pin on each row enters a clearance hole. Confirm the exact purchased DevKit orientation, header engagement and conductor clearance before power-up.

## Electrical and design rules

KiCad 10.0.6 ERC reported zero errors and zero warnings. DRC with schematic parity reported zero violations, zero unconnected items and zero parity issues using the v2.1 rule severities. The included reports list ignored rule categories. The receiver firmware cross-compiled. Simultaneous reception, controller programming, available rail margin during startup and actual packet-loss figures require hardware tests.

## Fabrication files

The four Gerber outline segments match the source edge coordinates and close a 55 × 69 mm rectangle. Both Excellon files match the source drill positions and diameters. There are 26 plated Ø0.30 mm vias, four Ø2.70 mm OLED holes and two Ø1.60 mm DevKit pin clearance holes. All six larger holes are unplated. The eight holes visible on each radio socket are in the socket housing.

## BOM and CPL

The schematic BOM, board footprints with front paste and CPL agree on all 29 designators in 16 component groups. All 148 front paste flashes match component pad centres. Rear paste has zero flashes. No plug-in module, antenna, mechanical hole or programming pad appears in either assembly CSV. Every CPL centre matches the board coordinates after conversion to the Gerber Y axis.

Projected supplier land centres fall inside their corresponding copper pads, including the alternating ESP32 strip terminations, LED anode/cathode, JST mounting tabs and regulator pin 1. The J8/J9 geometry check uses the Samtec drawing. The supplier model for those two placements still requires confirmation. JLCPCB rotations in the supplied CPL are 0° for J1/J2, 180° for J6/J7 and J8/J9, and 270° for U1/U2/U3. The file already incorporates the library rotation corrections. Inspect the new job preview at component level before release. [Samtec land drawing, page 2](https://suddendocs.samtec.com/prints/ssm-1xx-xxx-xx-xx-x-xx-footprint.pdf#page=2)

## Silkscreen and assembly view

Reviewed both exported legend layers, with the rear viewed from the rear. The front identifies USB-C direction, radio A and B, both pin-1 markers and SMA orientation. The rear displays the OLED mounting and cable directions, Vepando name, LeonardSEO mark and “AI credits: wvthoog” dedication. The smallest legend stroke plotted is 0.12 mm. Fine markings and white ink legibility on actual black mask require a printed sample. The interactive assembly view includes the ESP32 antenna, both SMA antennas, rear OLED, bare carrier and nominal grip clearance. Final supplier mapping, physical fit and RF operation remain open.
