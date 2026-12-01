# Vepando ESP32 Carrier v1.0-rc1

**Fabrication candidate.** Hold fabrication until the finished plated-hole tolerances and the fit of the selected components in the closed case have been confirmed.

The carrier measures **48.30 × 61.20 mm** on the outline centerline. The KiCad stack-up specifies 1.60 mm FR-4, two 35 µm copper layers, black solder mask, and white silkscreen. J1 and J2 use 19 contacts each at 2.54 mm pitch and 25.40 mm row spacing. The board powers its indicators, controls, and optional OLED from the DevKit's 3.3 V output. The case retains mechanical provisions for legacy modules.

## Design and fabrication files

- [KiCad project](KiCad/Vepando-Carrier.kicad_pro). Keep the footprint table, local footprints, and 3D models in the KiCad folder.
- [Gerbers and Excellon drills](JLCPCB-Gerbers-2L-Candidate.zip).
- [Full BOM](Carrier-BOM.csv) for the carrier and its separate assembly items. Stock figures are a dated snapshot.
- [JLCPCB SMD BOM](JLCPCB-SMD-BOM.csv) and [CPL](JLCPCB-SMD-CPL.csv). These cover eight parts, six on the front and two on the back. J1–J5 and SW2 are assigned to hand assembly.
- [Finished plated-hole requirements](JLCPCB-Finished-Drill-Requirements.csv) lists 51 holes in the same coordinate system as the Excellon file.
- [Verification and fabrication notes](Verification-Report.md), [enclosure files](Enclosure/README.md), and [attribution](Attribution.md).

## Assembly views

| View | File |
| --- | --- |
| Bare PCB | [Front and back](Images/PCB-Front-and-Back.png) |
| Populated PCB | [ESP32 and OLED](Images/PCB-with-Components.png) |
| Enclosure | [Cutaway, USB-C opening, and screw bosses](Images/PCB-in-DIY-Enclosure.png) |

The assembly images use the PCB and enclosure geometry with nominal component models. Verify the USB-C receptacle, cable, OLED, switch, and mounting hardware on the real assembly.
