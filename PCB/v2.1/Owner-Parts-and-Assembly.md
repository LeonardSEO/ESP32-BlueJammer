# Vepando v2.1 owner parts and assembly

**One complete carrier requires zero owner solder joints** when the DevKit and both radios arrive with their male pins factory fitted and the OLED has its STEMMA QT connector. Check the listing photos or packing specification for installed headers before purchase.

## Parts to buy or supply per carrier

| Quantity | Item | Required fit |
| ---: | --- | --- |
| 1 | OT8921 ESP32-WROOM-32U USB-C DevKit | 38 downward pins, 19 per row, 2.54 mm pitch, 25.40 mm row spacing, external antenna connector. |
| 2 | Ebyte E34-2G4H20D radio module | Exact seven-pin UART model with SMA-K jack and factory-installed downward 1×7 header. The common 2×4 SPI nRF24 module has a different connector and interface. |
| 1 | Adafruit 326 0.96-inch 128×64 I²C OLED | STEMMA QT revision with factory-fitted cable sockets. |
| 1 | STEMMA QT to STEMMA QT cable | Four conductors, JST SH 1.0 mm at both ends. Allow enough length to wrap around the right edge. |
| 2 | 2.4 GHz radio antennas | 50 Ω, standard SMA male with center pin for the Ebyte jacks. |
| 1 | 2.4 GHz ESP32 antenna assembly | Use an antenna with the mating IPEX lead for the OT8921. Count an antenna supplied with the DevKit toward this quantity. |
| 4 sets | Insulating OLED standoffs and matching low-profile fasteners | Fit the four Ø2.70 mm OLED holes. Establish spacer height and screw length on a dry fit. |
| 2 | Insulating radio supports | One under the SMA end of each seated module. Size to the measured underside gap. |
| 1 available | USB-C data and power cable | Used for programming, logging and powering the DevKit. |

## Assembly

1. With USB disconnected, mount the OLED at the rear. Plug the QT cable into the display and J3. Check fastener head clearance before inserting the front modules.
2. Align the DevKit on J1/J2/J8/J9 with USB-C facing the left edge. Pin position 7 of each row passes through its clearance hole. Seat both rows evenly.
3. Insert one radio into J6 and one into J7, shield up and SMA jacks facing the outer edge. Match pin 1 on each unkeyed socket before applying pressure. Fit the insulating supports.
4. Hold each SMA jack body while attaching its antenna. Attach the third antenna to the ESP32 and connect USB-C. The optional external control connectors J4 and J5 may stay empty.
5. For packet testing, follow the separate procedure for modem configuration and receiver firmware. A compatible source modem and USB adapter are shared bench equipment. [Packet measurement plan](../../RF-Measurement/v2.1/Packet-Measurement-Plan.md)

JLCPCB fits all nine carrier connectors, four capacitors, eight resistors, two LEDs, the regulator and the pushbutton on the front. Use the two assembly CSVs for that service. Confirm stock and placement orientation in the job preview. Connector engagement and hardware fit await a physical first article. [Connector drawings and fit notes](Connector-Review.md)
