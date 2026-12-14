# Two-node packet reception test

Use two independently USB-powered controllers, each with one nRF24L01+ breakout. Label the complete units A and B. Use a separate packet-test application on both controllers. The Vepando carrier and the archived binaries have no role in the experiment.

## Bench setup

Use the same wiring on both standalone ESP32 nodes. Connect breakout VCC to regulated 3.3 V, GND to GND, SCK to GPIO18, MOSI to GPIO23, MISO to GPIO19, CE to GPIO22 and CSN to GPIO21. Read the radio status over SPI and leave IRQ open. Identify each pin from the supplied breakout's markings and orientation. Place a 10 µF capacitor beside each radio's supply pins, positive to 3.3 V if polarized. Keep wiring lengths and supply arrangements fixed. Record the breakout model and antenna type on each node.

Use addressed packets on one fixed channel, for example RF_CH 40 (2440 MHz), 1 Mbit/s, −18 dBm, a 5-byte bench address and a 2-byte radio CRC. Disable auto-acknowledgment and retries at both ends. These settings measure first-transmission delivery. Use fixed 16-byte payloads, with four little-endian 32-bit words in order: test signature 0x56455032, run ID, sequence number, sequence number XOR 0xA5A5A5A5. Assign a new run ID to each direction and repeat. [Nordic nRF24L01+ Product Specification, sections 6–7](https://devzone.nordicsemi.com/cfs-file/__key/communityserver-discussions-components-files/4/nRF24L01P_5F00_PS_5F00_v1.0.pdf)

## Run procedure

1. Place both antennas upright at the same measured height, 1 m apart, in line of sight. Mark their positions and measure between antennas. Record surroundings and the test application version. Disable the controllers' own Wi-Fi and Bluetooth. Verify radio configuration readback on both nodes.
2. Arm B for the chosen run ID and clear its counters before starting A via USB. A attempts 1,000 packets, numbered 0–999, one per 100 ms. Log each sequence and local TX-complete status. Drain B's receive FIFO continuously and log each accepted sequence. Keep B listening for one second after the last transmission.
3. Match the two USB logs by run ID and sequence. Count a packet as sent when A reports local TX completion. Count each matching, valid received sequence once. Record duplicates, malformed payloads, foreign IDs and local transmit errors separately. Flag an RX log overflow, node reset or unmatched receive as an invalid run. Preserve both raw logs. Repeat B→A with a fresh ID.
4. Repeat each direction three times per condition. For the distance series use 1, 3 and 5 m with fixed antenna orientation. For the orientation series return to 1 m and rotate only B's antenna by 90° in the same fixture. Repeat the initial condition at the end to detect drift.

## Run log

Use one row per direction and run. Leave measured fields empty until a run finishes.

| Run ID / UTC | Direction | Repeat | Changed condition | Distance / height / A and B angles | Channel / rate / power | TX complete | RX unique matched | Lost | Loss % | Duplicates / TX errors | Log files / observations |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| | A→B | 1 | Baseline | | | | | | | | |

Lost = TX complete − RX unique matched. Loss (%) = 100 × lost / TX complete. A zero denominator makes the run invalid. Report valid runs separately, then pool counts within each direction and condition. This plan contains no measured range or packet-loss results.
