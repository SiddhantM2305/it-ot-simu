from pymodbus.server import StartTcpServer
from pymodbus.simulator import SimDevice, SimData, DataType


# OT-02 simulated device
device = SimDevice(
    1,
    simdata=[
        SimData(
            0,
            values=[300, 1, 250],
            datatype=DataType.REGISTERS,
        ),
    ],
)


print("OT-02 Modbus TCP Server")
print("IP: 10.20.2.2")
print("Port: 5020")
print("Holding Register 0: Temperature x10")
print("Holding Register 1: Status")
print("Holding Register 2: Value to be changed by IT")

StartTcpServer(
    device,
    address=("10.20.2.2", 5020),
)
