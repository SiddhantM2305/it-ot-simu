# IT-OT Simulation Environment

**Industrial Information Technology (IT) and Operational Technology (OT) Simulation**

A modular simulation environment developed to explore, implement and demonstrate communication between Industrial IT and OT systems using industrial communication protocols.

**Repository:** [it-ot-simu](https://github.com/SiddhantM2305/it-ot-simu)  
**Development Environment:** Ubuntu Linux  
**Programming Language:** Python  
**Project Status:** Under Development

---

## 1. Project Overview

The IT-OT Simulation project aims to create a virtual industrial environment in which different industrial devices, controllers and monitoring systems can communicate with each other.

The project focuses on understanding and implementing industrial communication protocols, simulating industrial devices, exchanging process data and eventually integrating these systems into a centralized monitoring environment.

Instead of requiring physical PLCs and industrial hardware for every experiment, this project uses software-based simulations to reproduce selected industrial communication scenarios.

The environment is being developed as independent modules so that each protocol can be implemented, tested and documented separately.

### Project Objectives

- Understand the architecture of Industrial IT and OT systems.
- Simulate industrial devices and controllers using Python.
- Implement industrial communication protocols.
- Exchange process data between virtual industrial devices.
- Explore communication between different protocols.
- Develop a foundation for IT-OT integration.
- Integrate simulated devices with monitoring and visualization platforms.
- Build a reusable environment for industrial automation experiments.

---

## 2. Implemented Work

The following modules and files currently exist in the repository.

### 2.1 Modbus TCP Simulation

**Directory:** `modbus/`

Modbus TCP is being explored as an industrial communication protocol for exchanging data between simulated industrial devices.

Existing files:

| File | Purpose |
|---|---|
| `python/ot01_server.py` | Python-based OT01 Modbus server |
| `python/ot02_server.py` | Python-based OT02 Modbus server |
| `Report_Modbus/Internship_Work_IT_OT_Modbus_TCP.tex` | LaTeX documentation |
| `Report_Modbus/modbus_write_configuration.png` | Modbus write configuration illustration |
| `Report_Modbus.zip` | Archived Modbus report |

The module includes two virtual OT device server scripts and supporting technical documentation.

**Previous simulation configuration:**

| Parameter | Configuration |
|---|---|
| Protocol | Modbus TCP |
| OT01 IP | 10.20.1.1 |
| OT02 IP | 10.20.1.2 |
| Port | 5020 |
| Holding Register 0 | Temperature × 10 |
| Holding Register 1 | Device status |

These are the previously used simulation parameters. Verify the current script configuration before running the simulation.

### 2.2 MQTT Simulation

**Directory:** `mqtt/`

MQTT is being explored for lightweight messaging and communication between industrial devices.

Existing files:

| File | Purpose |
|---|---|
| `python/ot01_mqtt.py` | OT01 MQTT communication script |
| `python/ot02_mqtt.py` | OT02 MQTT communication script |
| `demo.txt` | Demo notes |
| `MQTT.webm` | MQTT demonstration recording |
| `MQTT_Pre.webm` | MQTT presentation/demonstration recording |

**Previously used configuration:**

| Parameter | Configuration |
|---|---|
| Protocol | MQTT |
| Topic | `factory/ot01/command` |
| Client environment | Python |
| Communication | Publish/Subscribe |

The scripts form the starting point for further MQTT communication experiments.

### 2.3 CAN Bus Simulation

**Directory:** `can/`

This module explores CAN communication and its integration with MQTT.

Existing files:

| File | Purpose |
|---|---|
| `python/ot01_can.py` | OT01 CAN communication script |
| `python/can_mqtt_gateway.py` | CAN-to-MQTT gateway script |

**Previously used configuration:**

| Parameter | Configuration |
|---|---|
| CAN interface | `vcan0` |
| Communication | Virtual CAN |
| MQTT integration | Paho MQTT |
| MQTT topic | `factory/can/ot01` |

The CAN-to-MQTT gateway provides a foundation for exploring communication between field-level CAN devices and higher-level messaging systems.

### 2.4 Siemens S7 PLC Simulation

**Directory:** `s7/`

This module explores software-based simulation of Siemens S7 PLC communication.

Existing files:

| File | Purpose |
|---|---|
| `python/virtual_s7_plc.py` | Virtual S7 PLC simulation |
| `S7 demo doc.txt` | Demonstration documentation |

The objective is to simulate PLC-style data exchange and eventually connect the virtual PLC to other components of the IT-OT environment.

---

## 3. Project Directory Structure

The current repository structure is:

```text
IT-OT_Sim/
│
├── .gitignore
├── README.md
│
├── can/
│   ├── Report_CAN/
│   │   └── .gitkeep
│   │
│   ├── Report_can/
│   │   └── .gitkeep
│   │
│   ├── configs/
│   │   └── .gitkeep
│   │
│   ├── logs/
│   │   └── .gitkeep
│   │
│   └── python/
│       ├── can_mqtt_gateway.py
│       └── ot01_can.py
│
├── modbus/
│   ├── Report_Modbus/
│   │   ├── Internship_Work_IT_OT_Modbus_TCP.tex
│   │   └── modbus_write_configuration.png
│   │
│   ├── Report_Modbus.zip
│   │
│   ├── configs/
│   │   └── .gitkeep
│   │
│   ├── logs/
│   │   └── .gitkeep
│   │
│   └── python/
│       ├── ot01_server.py
│       └── ot02_server.py
│
├── mqtt/
│   ├── Report_MQTT/
│   │   └── .gitkeep
│   │
│   ├── configs/
│   │   └── .gitkeep
│   │
│   ├── logs/
│   │   └── .gitkeep
│   │
│   ├── python/
│   │   ├── ot01_mqtt.py
│   │   └── ot02_mqtt.py
│   │
│   ├── MQTT.webm
│   ├── MQTT_Pre.webm
│   └── demo.txt
│
└── s7/
    ├── Report_S7/
    │   └── .gitkeep
    │
    ├── configs/
    │   └── .gitkeep
    │
    ├── logs/
    │   └── .gitkeep
    │
    ├── python/
    │   └── virtual_s7_plc.py
    │
    └── S7 demo doc.txt
```

---

## 4. Why Are Some Folders Empty?

Some directories have intentionally been created even though their implementation is not complete.

These folders establish a consistent structure for future development.

Git does not track empty directories. Therefore, `.gitkeep` placeholder files have been added.

| Directory | Intended Purpose | Current Status |
|---|---|---|
| `can/Report_CAN/` | CAN technical reports and documentation | Empty |
| `can/Report_can/` | Additional CAN documentation placeholder | Empty |
| `can/configs/` | CAN configuration files | Empty |
| `can/logs/` | CAN simulation logs | Empty |
| `modbus/configs/` | Modbus server and client configurations | Empty |
| `modbus/logs/` | Modbus communication logs | Empty |
| `mqtt/Report_MQTT/` | MQTT technical reports | Empty |
| `mqtt/configs/` | MQTT broker and client configurations | Empty |
| `mqtt/logs/` | MQTT communication logs | Empty |
| `s7/Report_S7/` | Siemens S7 documentation and reports | Empty |
| `s7/configs/` | PLC simulation configurations | Empty |
| `s7/logs/` | PLC communication logs | Empty |

**Important:** These folders are intentional. Do not delete them simply because they are currently empty.

As development progresses, the appropriate configuration files, logs, reports and documentation should be added to them.

---

## 5. Development Environment

The project has been developed using Ubuntu Linux.

Previously established environment:

| Component | Technology |
|---|---|
| Operating System | Ubuntu Linux |
| Programming Language | Python |
| Code Editor | Nano / Terminal |
| Version Control | Git |
| Remote Repository | GitHub |
| Industrial Protocol | Modbus TCP |
| Messaging Protocol | MQTT |
| Field Communication | CAN Bus |
| PLC Simulation | Siemens S7-style virtual PLC |
| MQTT Library | Paho MQTT |
| CAN Interface | SocketCAN / vcan0 |

Other tools used during development include:

- Node-RED for industrial flow-based integration.
- Python virtual environments for dependency management.
- GitHub for source-code management and version tracking.

---

## 6. Repository Setup

Clone the repository:

```bash
git clone https://github.com/SiddhantM2305/it-ot-simu.git
```

Navigate to the project:

```bash
cd it-ot-simu
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies only after checking the requirements of the individual modules.

For example, the MQTT module uses Paho MQTT:

```bash
pip install paho-mqtt
```

The exact dependencies for Modbus, CAN and S7 should be verified against their Python scripts before installation.

---

## 7. Development Guidelines

The project follows a modular development approach.

Each protocol should:

1. Have its own Python implementation.
2. Store configuration files in its respective `configs/` directory.
3. Store execution logs in its respective `logs/` directory.
4. Maintain documentation and reports in its respective report directory.
5. Be tested independently before integration with other modules.

Avoid mixing protocol-specific implementations unless developing a dedicated gateway or integration component.

Before modifying an existing script, inspect its current implementation and understand its communication flow.

---

## 8. Planned Development

The following are proposed development activities, not claims of completed functionality.

| Module | Planned Development |
|---|---|
| Modbus TCP | Improve server/client simulation and register monitoring |
| MQTT | Broker configuration and device-to-device messaging |
| CAN Bus | Improve virtual CAN communication and gateway testing |
| S7 PLC | Extend virtual PLC functionality and data exchange |
| Integration | Connect different protocol modules |
| Node-RED | Develop industrial monitoring and visualization flows |
| Dashboard | Centralized IT-OT monitoring |
| Logging | Structured communication and event logging |
| Documentation | Complete technical reports for all modules |

### Future Architecture

The intended architecture is to have multiple simulated industrial devices communicating through different protocols, with a common monitoring and integration layer.

```text
             INDUSTRIAL IT LAYER
                     |
              Monitoring System
                     |
               Node-RED / UI
                     |
             Integration Layer
                     |
       +-------------+-------------+
       |             |             |
     MQTT          Gateway       Modbus
       |             |             |
       |            CAN            |
       |             |             |
       +-------------+-------------+
                     |
               INDUSTRIAL OT
                     |
           Virtual Industrial Devices
                     |
             Virtual S7 PLC
```

This is a conceptual target architecture. Individual connections and integrations must be implemented and tested.

---

## 9. Version Control

The project is maintained using Git and GitHub.

Repository:

https://github.com/SiddhantM2305/it-ot-simu

To check changes:

```bash
git status
```

To stage changes:

```bash
git add .
```

To commit:

```bash
git commit -m "Describe your changes"
```

To upload:

```bash
git push
```

To download the latest changes:

```bash
git pull
```

---

## 10. Project Status

This repository is an evolving industrial simulation environment.

The initial development covers Modbus TCP, MQTT, CAN Bus and virtual S7 PLC simulation.

The existing Python scripts, demonstration recordings and Modbus documentation provide the foundation for further work.

Some directories are deliberately empty and reserved for future configurations, logs, reports and integration activities.

The next development stage is to verify each existing module, document its execution procedure, test its communication functionality and gradually integrate the modules into a unified IT-OT simulation environment.

---

**Maintained by:** Siddhant Monde  
**Repository:** SiddhantM2305/it-ot-simu  
**Platform:** Ubuntu Linux  
**Project:** Industrial IT-OT Simulation Environment
