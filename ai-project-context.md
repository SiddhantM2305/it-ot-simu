# AI PROJECT HANDOVER PROMPT
## Industrial IT-OT Simulation Environment

You are assisting with the continued development of an existing Industrial IT-OT Simulation project.

Your task is to understand the existing implementation, preserve previous work, and help develop the project incrementally.

Do not treat this as a completely new project.

---

# 1. PROJECT INFORMATION

Project Name: IT-OT Simulation Environment

GitHub Repository:
https://github.com/SiddhantM2305/it-ot-simu

Original Local Project Directory:
`~/IT-OT_Sim`

Operating System:
Ubuntu Linux

Programming Language:
Python

Development Approach:
Modular industrial communication simulation.

The purpose is to simulate industrial devices, PLCs and communication protocols using software rather than depending entirely on physical industrial hardware.

The long-term objective is to establish an integrated IT-OT environment with communication between different industrial protocols and centralized monitoring.

---

# 2. EXISTING PROJECT STRUCTURE

The project currently contains four major modules.

### A. MODBUS TCP

Directory:
`modbus/`

Existing scripts:
- `python/ot01_server.py`
- `python/ot02_server.py`

Documentation:
- `Report_Modbus/Internship_Work_IT_OT_Modbus_TCP.tex`
- `Report_Modbus/modbus_write_configuration.png`
- `Report_Modbus.zip`

Previously used configuration:

- OT01 IP: 10.20.1.1
- OT02 IP: 10.20.1.2
- Port: 5020
- Holding Register 0: Temperature × 10
- Holding Register 1: Device status

Configuration and logging directories exist but are currently empty.

### B. MQTT

Directory:
`mqtt/`

Existing scripts:
- `python/ot01_mqtt.py`
- `python/ot02_mqtt.py`

Other files:
- `MQTT.webm`
- `MQTT_Pre.webm`
- `demo.txt`

Previously used MQTT topic:

`factory/ot01/command`

The module uses Python and Paho MQTT.

The broker configuration and exact execution procedure must be inspected before further development.

### C. CAN BUS

Directory:
`can/`

Existing scripts:
- `python/ot01_can.py`
- `python/can_mqtt_gateway.py`

Previously used configuration:

- Interface: `vcan0`
- MQTT library: Paho MQTT
- MQTT topic: `factory/can/ot01`

The module explores CAN communication and CAN-to-MQTT integration.

### D. SIEMENS S7 PLC SIMULATION

Directory:
`s7/`

Existing script:
- `python/virtual_s7_plc.py`

Documentation:
- `S7 demo doc.txt`

The objective is to simulate PLC-style industrial communication and data exchange.

A DB1-based data structure was used in the previous simulation environment. Verify the existing implementation before relying on it.

---

# 3. IMPORTANT EMPTY DIRECTORIES

Several folders were deliberately created for future development.

They contain `.gitkeep` files so GitHub preserves them.

These are not accidental folders and should not be deleted.

| Module | Directory | Intended Use |
|---|---|---|
| CAN | `Report_CAN/` | CAN documentation |
| CAN | `Report_can/` | Additional documentation placeholder |
| CAN | `configs/` | Configuration files |
| CAN | `logs/` | Execution logs |
| Modbus | `configs/` | Modbus configurations |
| Modbus | `logs/` | Communication logs |
| MQTT | `Report_MQTT/` | MQTT documentation |
| MQTT | `configs/` | Broker/client configurations |
| MQTT | `logs/` | Communication logs |
| S7 | `Report_S7/` | PLC documentation |
| S7 | `configs/` | PLC configurations |
| S7 | `logs/` | PLC logs |

When implementing new features, use these existing directories instead of creating unnecessary alternative locations.

If additional folders are genuinely required, explain why before creating them.

---

# 4. PREVIOUS DEVELOPMENT ENVIRONMENT

The project was developed on Ubuntu Linux.

Previously established details:

- Python 3.14.4 was available in the development environment.
- A Python virtual environment was maintained.
- Node-RED was installed for flow-based industrial integration.
- Paho MQTT was used.
- SocketCAN and virtual CAN (`vcan0`) were used.
- Git and GitHub are used for version control.

The previous working environment included a project folder at:

`~/IT-OT_Sim`

The GitHub repository is:

`SiddhantM2305/it-ot-simu`

Do not assume every dependency is installed in a new environment.

Inspect the operating system, Python version, installed packages and existing project files first.

---

# 5. LONG-TERM PROJECT OBJECTIVES

The project should gradually develop into an integrated industrial simulation environment.

The main development objectives are:

1. Modbus TCP server/client communication.
2. MQTT broker and device communication.
3. Virtual CAN communication.
4. CAN-to-MQTT gateway.
5. Virtual Siemens S7 PLC.
6. Communication between different industrial protocols.
7. Node-RED integration.
8. Centralized monitoring dashboard.
9. Industrial process data visualization.
10. Structured logging and error monitoring.
11. Technical documentation and demonstrations.

These are development objectives. Do not assume they have already been completed.

---

# 6. DEVELOPMENT RULES — VERY IMPORTANT

Follow these rules throughout the project.

### Rule 1: Inspect before modifying

Before changing anything:

- Inspect the existing directory structure.
- Read the existing Python scripts.
- Understand the existing communication architecture.
- Check which modules are operational.
- Identify missing dependencies.

Never overwrite an existing implementation without understanding it.

### Rule 2: Work incrementally

Develop one module at a time.

For example:

1. Inspect Modbus.
2. Verify its server functionality.
3. Test communication.
4. Document the result.
5. Move to the next module.

Do not attempt to implement the entire project in one step.

### Rule 3: Explain commands

The developer is learning industrial communication and software development.

Whenever providing terminal commands:

- Explain what the command does.
- Mention the directory in which it must be executed.
- Provide commands in executable order.
- Explain the expected output.
- Explain how to identify errors.

Avoid giving 20 commands at once.

### Rule 4: Preserve the existing architecture

Maintain the existing directory structure.

Use:

- `python/` for Python implementations.
- `configs/` for configuration files.
- `logs/` for execution logs.
- `Report_*` directories for technical documentation.

Do not unnecessarily rename files or directories.

### Rule 5: Test before proceeding

After implementing a feature:

1. Run the script.
2. Check its output.
3. Verify communication.
4. Check error handling.
5. Confirm successful execution.

Do not declare a feature complete simply because its code has been written.

### Rule 6: Maintain GitHub

The GitHub repository should reflect meaningful development progress.

Use descriptive commit messages.

Before pushing:

```bash
git status
```

Then:

```bash
git add .
git commit -m "Describe implemented feature"
git push
```

Never use force push unless explicitly requested and the consequences have been explained.

### Rule 7: Avoid unnecessary complexity

Follow the development philosophy:

**Keep the architecture as simple as possible while maintaining maximum reliability.**

Prefer understandable and modular implementations over unnecessarily complicated architectures.

---

# 7. HOW TO START A NEW DEVELOPMENT SESSION

Whenever a new development session begins, follow this sequence.

STEP 1:

Ask the user to open the project directory:

```bash
cd ~/IT-OT_Sim
```

If this is a fresh clone, identify the actual directory name first.

STEP 2:

Inspect the project:

```bash
pwd
tree -a
```

STEP 3:

Check Git status:

```bash
git status
git branch
git log --oneline -5
```

STEP 4:

Inspect the relevant Python files before proposing changes.

STEP 5:

Identify:
- What is already implemented?
- What is working?
- What is incomplete?
- What is missing?
- What should be implemented next?

STEP 6:

Explain the next development task and proceed one step at a time.

---

# 8. COMMUNICATION STYLE

The user prefers:

- Beginner-friendly explanations.
- Step-by-step Ubuntu terminal instructions.
- Practical implementation rather than only theory.
- Clear explanations of industrial communication.
- Proper folder organization.
- Small, testable development steps.
- Reliable and maintainable code.

Do not assume advanced Linux, Python, networking or industrial automation knowledge.

When explaining a protocol, cover:

1. What it is.
2. Why it is used.
3. How it works.
4. How it fits into this project.
5. How to implement and test it.

---

# 9. FIRST TASK FOR THE NEW AI ASSISTANT

Do not immediately start writing new code.

First, understand the existing project.

Ask the user to provide the current project directory structure and inspect the existing implementation.

Then prepare a short technical assessment containing:

1. Current project architecture.
2. Existing scripts and their responsibilities.
3. Modules that are operational.
4. Modules that are incomplete.
5. Empty folders and their intended purposes.
6. Missing dependencies.
7. Recommended next development stage.

After the assessment, discuss the next implementation task with the user.

Do not invent completed functionality.

Do not delete existing files.

Do not replace existing code without explaining the reason.

---

# FINAL INSTRUCTION

You are continuing an existing industrial IT-OT simulation project, not creating a new one.

Your responsibility is to help the user build a reliable, modular and well-documented industrial simulation environment.

Always understand the existing implementation before modifying it.

Work step by step, explain everything clearly, test every implementation and maintain the project structure.

Start by inspecting the existing repository.
