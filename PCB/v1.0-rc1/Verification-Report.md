# Verification and fabrication notes

## Release checks

| Check | Result |
| --- | --- |
| KiCad 10.0.6 ERC | 0 violations. |
| KiCad DRC and schematic parity | 0 violations, 0 unconnected items, 0 parity issues. The project keeps its original rule settings. |
| Electrical and mechanical PCB data | 73 pad positions, dimensions, drills, and assignments checked against the prior candidate. All 253 routed objects are unchanged. The English silkscreen and revision label were regenerated with the Gerbers. |
| Fabrication ZIP | Nine Gerber layers, two Excellon drill files, and the Gerber job file. The copper, solder mask, solder paste, outline, and drilling geometry match the prior candidate. The drill table matches all 51 component-hole coordinates and diameters. |
| BOM and CPL | Same eight SMD references and placements. The assembly file includes both sides. |
| Enclosure | STL binaries unchanged. The translated 3MF retains the same mesh data, build placement, and printer settings. |
| Firmware | All 20 `.bin` files retain their original relative names, sizes, and SHA-256 hashes. |

## Finished plated-hole tolerances

| Component | Count | Finished diameter | Required range |
| --- | ---: | ---: | ---: |
| J1/J2, Mill-Max 834-43-019-10-001000 | 38 | 1.17 ± 0.05 mm | 1.12–1.22 mm |
| J3–J5, Harwin M20-999 series | 9 | 1.02 ± 0.05 mm | 0.97–1.07 mm |
| SW2, Alps Alpine SKHHDHA010 | 4 | 1.00 ± 0.05 mm | 0.95–1.05 mm |

JLCPCB's standard PTH tolerance is +0.13/−0.08 mm. It exceeds the ranges above. Obtain confirmation that JLCPCB can hold these finished diameters for round, soldered PTH holes on this two-layer, 1.60 mm FR-4 PCB. The drill requirements CSV uses the same axes and origin as Excellon. [JLCPCB manufacturing capabilities](https://jlcpcb.com/capabilities/Capabilities)

> Please confirm before fabrication whether you can guarantee these finished plated through-hole diameters on the two-layer, 1.60 mm rigid FR-4 board. J1/J2 (38 holes): 1.17 ± 0.05 mm. J3–J5 (9 holes): 1.02 ± 0.05 mm. SW2 (4 holes): 1.00 ± 0.05 mm. These are round PTH holes for soldered component leads. The listed sizes are finished diameters after plating and surface finish. See the attached CSV for hole identifiers and coordinates in the same origin and axes as the Excellon file. Please flag any group you cannot hold. This is an engineering inquiry only.

## Checks still open

- Confirm the 38-pin DevKit footprint and the ten used pin assignments, USB-C position, cable insertion, and 3.3 V output. Check the sockets, switch, OLED, cable routing, and screws with the enclosure closed.
- Review the JLCPCB Gerber and placement previews on both sides. Check D1 and D2 polarity against pad 1 and confirm the current part availability at the time of fabrication.
