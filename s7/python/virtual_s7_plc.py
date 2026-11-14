import snap7
from snap7.server import Server
from snap7.type import SrvArea
from ctypes import c_char
import struct
import time

# Create virtual S7 PLC server
server = Server()

# DB1 memory: 12 bytes
db1_data = bytearray(12)

# Create ctypes view of the bytearray
db1 = (c_char * 12).from_buffer(db1_data)

# Register DB1
server.register_area(SrvArea.DB, 1, db1)

# Start S7 server on non-privileged port
server.start(tcp_port=1102)

print("===================================")
print("     VIRTUAL SIEMENS S7 PLC")
print("===================================")
print("PLC IP     : 127.0.0.1")
print("S7 Port    : 1102")
print("Data Block : DB1")
print("-----------------------------------")
print("DB1:")
print("  DBB0-3  = Temperature")
print("  DBB4-7  = Humidity")
print("  DBB8-11 = Status")
print("===================================")

try:
    while True:

        # Simulated PLC values
        temperature = 30.5
        humidity = 62.0
        status = 1

        # Write values into DB1
        db1_data[0:4] = struct.pack(">f", temperature)
        db1_data[4:8] = struct.pack(">f", humidity)
        db1_data[8:12] = struct.pack(">i", status)

        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopping virtual PLC...")
    server.stop()
