# ESP32-BlueJammer

A Bluetooth 4.0/5.0 jammer built around the ESP32. Uses the chip's RF capabilities to flood the 2.4 GHz band with noise, disrupting Bluetooth connections in the surrounding area.

![PCB](PCB/v1.0-rc1/Images/PCB-Front-and-Back.png)

## Features

- Bluetooth 4.0/5.0 jamming up to ~10 meters
- Configurable power output via software and hardware jumpers
- 0.96" I²C OLED status display (optional)
- Compact two-layer PCB design
- USB-C powered — works with any power bank

## Hardware

- ESP32-WROOM-32 (38-pin DevKit)
- 0.96" I²C OLED display (SSD1306, optional)
- RF front-end with configurable gain stages
- Power regulation for clean 3.3V/5V rails

## Firmware

Multiple firmware variants are provided for different use cases:

| Variant | Description |
|---------|-------------|
| Generic | Basic jamming without OLED display |
| OLED | Full control with on-screen status and menu |

Firmware binaries are located in the [Firmware](Firmware/) directory, organized by variant and channel count.

## Flashing

### Web Flasher (Recommended)

The easiest way to flash your ESP32:

1. Visit [ESP32-BlueJammerFlasher](https://esp32-bluejammerflasher.pages.dev/)
2. Select firmware type: "Generic" or "0.96 OLED"
3. Choose the firmware variant you want
4. Connect your ESP32 via USB data cable
5. Click "Flash" and wait for completion

### Manual Flashing

For advanced users who prefer manual flashing:

1. Download the `.bin` files from the [Firmware](Firmware/) directory
2. Use `esptool.py` or your preferred flasher
3. Flash to your ESP32

If your ESP32 is not recognized by your system, install the [CP210x USB drivers](https://www.silabs.com/documents/public/software/CP210x_Windows_Drivers.zip).

## PCB

The re-fabricated PCB design is available in the [PCB/v1.0-rc1](PCB/v1.0-rc1/) directory, including:

- KiCad project files
- Gerber files for manufacturing
- BOM and CPL files for assembly
- Assembly images and documentation

## Enclosure

3D-printable enclosure files are provided in the [3D files](3D files/) and [carrier-prototype-stl-module-layout](carrier-prototype-stl-module-layout/) directories.

## Attribution

Based on the original [ESP32-BlueJammer](https://github.com/EmenstaNougat/ESP32-BlueJammer) firmware and design. This repository contains the re-fabricated PCB, enclosure, and firmware binaries.