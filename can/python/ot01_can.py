import can
import time

bus = can.Bus(
    interface="socketcan",
    channel="vcan0"
)

print("OT-01 CAN device started")
print("Sending temperature and humidity data...")

temperature = 30.3
humidity = 61

while True:

    # Temperature
    temp_value = int(temperature * 10)

    temp_data = temp_value.to_bytes(2, byteorder="big")

    temp_msg = can.Message(
        arbitration_id=0x101,
        data=temp_data,
        is_extended_id=False
    )

    bus.send(temp_msg)

    # Humidity
    humidity_data = humidity.to_bytes(2, byteorder="big")

    humidity_msg = can.Message(
        arbitration_id=0x102,
        data=humidity_data,
        is_extended_id=False
    )

    bus.send(humidity_msg)

    print(f"Temperature: {temperature} °C | Humidity: {humidity}%")

    time.sleep(2)
