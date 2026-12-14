# Fixed-address packet receivers for carrier v2.2

U2 and U3 run the same [receiver firmware](Packet-Receiver/receiver.c). Each owns one nRF24 SPI socket. Both listen continuously and independently. The ESP32 receives their outputs at 9600 baud, 8N1 on GPIO34 and GPIO35, so the existing [counter and OLED firmware](../v2.1/Receiver/) and [sequence summarizer](../v2.1/summarize.py) remain compatible. The E34-specific sender and its address prefix target a different modem protocol.

Build in Packet-Receiver with `make CROSS=riscv-none-elf-` or set CROSS to a matching RV32E GCC toolchain prefix. The included receiver.bin is a raw flash image for both CH32V003F4P6 controllers. Use the programming contacts described in the [owner instructions](../../PCB/v2.2/Owner-Assembly.md). The firmware uses the reset 24 MHz internal oscillator. The USART output carries only complete 16-byte measurement records with the expected magic and sequence check word.

## First packet test

Use an owned, packet-mode nRF24 transmitter on channel 76 (2476 MHz), 1 Mbit/s, two-byte hardware CRC, five-byte address, static payload of 16 bytes, pipe 0 and automatic acknowledgements disabled. Use address bytes 56 45 50 32 32 in SPI write order. Both receivers listen for that same address. Record submissions at the source. Pack four little-endian 32-bit words per test packet, in order: 0x56455032, run ID, sequence, and sequence XOR 0xA5A5A5A5.

Start with ten packets at 100 ms intervals. Look for each sequence under both A and B in the host log. For a comparison run, log N submitted sequences starting at zero, channel settings and the one changed condition (for example antenna separation or orientation). Count unique valid sequences separately per receiver and report N minus that count as missing. With no ACKs the source count means submitted packets. Host serial timestamps are processing times. At higher packet rates the UART and three-deep radio FIFO can contribute to loss. No RF run or measured packet-loss result is included in this release.

References: [Nordic nRF24L01+ specification](https://docs.nordicsemi.com/bundle/nRF24L01P_PS_v1.0/page/key_features.html), [WCH CH32V003 documentation](https://www.wch-ic.com/products/CH32V003.html), [WCH register definitions](https://github.com/openwch/ch32v003/blob/main/EVT/EXAM/SRC/Peripheral/inc/ch32v00x.h).
