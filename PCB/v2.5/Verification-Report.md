# Vepando v2.5 mechanical draft

**Do not fabricate.** J6 and J7 have power and ground. Each socket's CE, CSN, SCK, MOSI and MISO stops at the socket. Consequently, the ESP32 cannot receive packets through either socket on this draft. Pin 8 (IRQ) is unused on both sockets, as specified by the owner.

## Hardware and assembly

The carrier measures 55 × 69 mm. J6 and J7 accept downward-facing 2×4 pins at 2.54 mm pitch. Their centres are 29.8 mm apart, giving 14.5 mm between the nominal 15.3 mm module bodies. The estimate excludes antenna hardware and manufacturing tolerances. J8 and J9 retain the ESP32 DevKit sockets. SW1 selects MODE at GPIO26. The carrier retains USB-C power through the DevKit, the J3 OLED cable socket and the four OLED mounting holes. The two CH32 controllers, their bypass capacitors, UART bias resistors and programming contacts have been removed.

Use **Radio sockets** in the standalone viewer to inspect both contact grids. **Insertion view** shows how to align the module ground pin with the socket corner mark. **MODE switch** shows the slide direction. Physical insertion, switch access and antenna clearance still require a first article.

## Optional battery

USB-only assembly uses the same BOM. For battery operation, connect a regulated 5 V USB power bank to the DevKit USB-C port. A separate protected single-cell battery and a commercial charger with a regulated 5 V USB output are another option. The Seeed LiPo Rider Plus provides both functions. Match the battery polarity and permitted charging current to the selected power module. The carrier has no direct cell input or on-board charger. The external supply uses the DevKit USB port, so that port is occupied during battery operation. [Seeed power module documentation](https://wiki.seeedstudio.com/Lipo-Rider-Plus/)

## Checks performed

| Check | Result |
| --- | --- |
| KiCad ERC | 0 errors, 10 isolated-pin-label warnings, one for each open radio control or data signal. |
| KiCad DRC and schematic parity | 0 violations, 0 unconnected items reported by DRC, 0 parity differences. Each open signal is also a single-pad net in the schematic. |
| Radio and switch pads | Read back both eight-pad socket footprints and the grounded, active-low MODE switch with KiCad MCP. |
| Top-side population | Compared BOM designators, native KiCad placement output and front paste pads. All three contain the same 21 SMD placements in 13 BOM groups. |
| Placement and rotation | Projected the existing supplier package drawings against 143 paste-pad centres. Each projected centre fell within its corresponding copper pad. |
| Mechanical Gerbers | Exported both copper, mask, paste and silkscreen layers, board outline and separate plated and non-plated Excellon files. These represent the incomplete electrical design. |
| Supplier acceptance | Library geometry was checked from the existing project data. JLCPCB placement approval and current availability for ten boards have not been verified for this draft. |
| Functional verification | Physical fit, power under load and simultaneous packet reception are untested. |
