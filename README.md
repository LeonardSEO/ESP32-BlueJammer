# ESP32-BlueJammer

A Bluetooth 4.0/5.0 jammer based on the ESP32. Uses the ESP32's WiFi transceiver to flood the 2.4 GHz band with noise, disrupting Bluetooth connections in the surrounding area.

![PCB](PCB/v1.0-rc1/Images/PCB-Front-and-Back.png)

## Features

- **Bluetooth 4.0/5.0 jamming** — disrupts BLE connections up to ~10 meters
- **Configurable power output** — via software and hardware jumpers
- **OLED status display** — shows jamming mode and power level
- **Compact PCB design** — fits in the included enclosure
- **USB-C powered** — works with any power bank

## Hardware

- ESP32-WROOM-32 (38-pin)
- 0.96" I²C OLED display (SSD1306)
- RF front-end with configurable gain stages
- Power regulation for clean 3.3V/5V rails

## PCB Versions

- [PCB v1.0-rc1](PCB/v1.0-rc1/README.md) — KiCad project, Gerbers, BOM, CPL, and assembly images

## Firmware

- [Firmware archive](Firmware/) — Original binaries and source structure
- Based on the ESP-IDF framework with custom jamming routines

## Enclosure

3D-printable enclosure included in [3D files](3D files/) with USB-C port cutout and display window.

## Attribution

Original firmware concept and design from [EmenstaNougat/ESP32-BlueJammer](https://github.com/EmenstaNougat/ESP32-BlueJammer). This repo contains the re-fabricated PCB, enclosure, and firmware binaries.