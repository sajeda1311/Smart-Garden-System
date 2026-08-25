# Smart Garden System

A Python prototype for an automated irrigation system that monitors soil-moisture conditions, applies threshold-based watering logic, and displays the current status through a small Flask dashboard.

## Motivation

Manual watering can waste water, miss changing soil conditions, and make plant care difficult when users are away. This project explores a simple embedded-systems architecture that can sense moisture, make a watering decision, control a pump, and expose the result remotely.

## Goals

- Monitor soil moisture continuously.
- Trigger irrigation only when the measured value falls below a configurable threshold.
- Separate sensing, decision logic, pump control, and web presentation into maintainable modules.
- Provide a safe software prototype before connecting physical Raspberry Pi GPIO hardware.
- Create a foundation for remote monitoring and data-driven plant care.

## Current implementation

- Configurable sensor and pump pins in `config.py`.
- Randomized soil-moisture readings for hardware-free simulation.
- Threshold-based control logic in `src/main.py`.
- Pump on/off sequence and configurable watering duration.
- Flask dashboard showing simulated moisture and Dry/Good status.
- Minimal project structure that separates device logic from the web interface.

## Accomplishments

- Built an end-to-end simulation of the sense-decide-actuate workflow.
- Created reusable sensor and pump-control modules rather than placing all logic in one script.
- Demonstrated how the embedded controller and monitoring interface can evolve independently.
- Established the control logic needed for later Raspberry Pi, sensor, and relay integration.

## Architecture

```text
Soil moisture input
        |
        v
Sensor module -> Threshold decision -> Pump-control module
        |
        v
Flask monitoring dashboard
```

## Project structure

```text
Smart-Garden-System/
├── config.py
├── requirements.txt
├── src/
│   ├── main.py
│   ├── sensor.py
│   └── pump_control.py
└── web/
    ├── app.py
    └── templates/index.html
```

## Getting started

```bash
git clone https://github.com/sajeda1311/Smart-Garden-System.git
cd Smart-Garden-System
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Run the dashboard prototype:

```bash
python web/app.py
```

Open `http://127.0.0.1:5000` in a browser.

Run the controller simulation from the repository root:

```bash
PYTHONPATH=.:src python src/main.py
```

## Current status and limitations

The public repository contains a **software simulation**, not a production hardware driver. `sensor.py` generates random values, the pump module prints state changes instead of switching GPIO, and the dashboard generates its own sample value rather than reading a shared device state. The controller loop also needs a regular polling delay for long-running deployment.

## Hardware roadmap

- Replace the simulated sensor with calibrated GPIO or ADC readings.
- Control a relay-protected water pump through Raspberry Pi GPIO.
- Share live device state with the Flask dashboard.
- Add timestamps, history, and alerts.
- Add manual override, maximum run time, and dry-run protection.
- Store configuration outside source code and add automated tests around threshold behavior.

## Author

**Sajeda Patel**

