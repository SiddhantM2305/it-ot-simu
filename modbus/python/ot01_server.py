import random

from pymodbus.server import StartTcpServer
from pymodbus.simulator import SimDevice, SimData, DataType


# Dynamic temperature action
async def temperature_action(
    function_code,
    start_address,
    address,
    count,
    current_registers,
    set_values,
):
    # Only change temperature when registers are being read
    if set_values is None and function_code == 3:
        # Generate temperature between 20.0°C and 35.0°C
        temperature = random.randint(200, 350)

        # Register 0 = temperature x10
        if current_registers:
            current_registers[0] = temperature

        print(f"OT-01 Temperature: {temperature / 10:.1f} °C")


# OT-01 simulated device
device = SimDevice(
    1,
    simdata=[
        SimData(
            address=0,
            values=[250, 1],
            datatype=DataType.REGISTERS,
        ),
    ],
    action=temperature_action,
)


print("OT-01 Modbus TCP Server")
print("IP: 10.20.1.2")
print("Port: 5020")
print("Register 0: Temperature x10")
print("Register 1: Status")


StartTcpServer(
    device,
    address=("10.20.1.2", 5020),
)
