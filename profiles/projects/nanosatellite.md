---
name: NanoSatellite Simulator
tags:
  - C
  - C++
  - STM32
  - FreeRTOS
  - Embedded Systems
  - UART
  - TCP/IP
  - FatFS
  - Linux
url: https://github.com/RonHachmon/NanoSatellite
date: 2025-06
---

Embedded STM32 firmware with a C++ ground station emulating a nanosatellite system. The firmware collects sensor data (temperature, humidity, light), manages operational modes (Normal/Error/Safe), logs to SD card via FatFS, and communicates over UART. The C++ gateway relays UART packets to multiple TCP clients, enabling remote command and telemetry monitoring.
