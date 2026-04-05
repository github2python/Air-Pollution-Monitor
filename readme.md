# IoT-Based Air Pollution Monitor (SITL Simulation) 🌱

An end-to-end simulated Internet of Things (IoT) pipeline for monitoring environmental air quality in real-time. Developed as a mid-semester project using Software-in-the-Loop (SITL) emulation.

## 👥 Team Members

- **Divyanshu Tyagi** (21JE0321) - _Project Lead & Firmware_
- **Anubhav Singh** (21JE0141) - _Cloud & API Integration_
- **Abhishek Tak** (21JE0979) - _Hardware Simulation_
- **Ram Kumar** (21JE0745) - _Data & Mathematical Calibration_
- **Anand Bharti** (21JE0102) - _QA & Documentation_

## 📝 Project Overview

This project simulates an **MQ-135 Gas Sensor** reading environmental pollutants using an **ESP32 Microcontroller**. Because physical hardware is prone to environmental inconsistencies during testing, we utilized the **Wokwi IoT Simulator** to emulate the hardware layer.

The simulated microcontroller reads analog voltages (via a potentiometer), mathematically converts them into a 0-1000 Parts Per Million (PPM) scale, and pushes the payload over a virtual Wi-Fi gateway via raw TCP Sockets to a **ThingSpeak Cloud Dashboard** for live time-series visualization.

## 🛠 Tech Stack

- **Microcontroller:** ESP32 (Simulated)
- **Sensor Emulation:** Analog Potentiometer (0-3.3V mapped to 0-4095 ADC)
- **Firmware:** MicroPython
- **Network Protocol:** HTTP GET via raw TCP Sockets
- **Cloud Platform:** MathWorks ThingSpeak API

## 🚀 How to Run the Simulation

1. Open the [Wokwi Simulation Environment](https://wokwi.com/projects/new/micropython-esp32).
2. Replace the `main.py` code with the one provided in this repository.
3. Open the `diagram.json` tab and paste the JSON configuration provided here to auto-wire the virtual hardware.
4. Insert your personal ThingSpeak `Write API Key` in the configuration section of `main.py`.
5. Click **Play**. Adjust the potentiometer slider to simulate fluctuating gas levels and watch the live updates on your ThingSpeak dashboard!

## 🔌 Virtual Pin Mapping

| Component         | Pin   | ESP32 Pin | Note                    |
| :---------------- | :---- | :-------- | :---------------------- |
| **Potentiometer** | `VCC` | `3V3`     | Power                   |
| **Potentiometer** | `GND` | `GND`     | Ground                  |
| **Potentiometer** | `SIG` | `34`      | ADC Input (`ATTN_11DB`) |
