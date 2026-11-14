import can
import paho.mqtt.client as mqtt

# CAN setup
bus = can.Bus(
    interface="socketcan",
    channel="vcan0"
)

# MQTT setup
MQTT_BROKER = "localhost"
MQTT_PORT = 1883

client = mqtt.Client()
client.connect(MQTT_BROKER, MQTT_PORT, 60)

print("CAN → MQTT Gateway started")
print("Listening on vcan0...")


while True:

    msg = bus.recv()

    if msg is None:
        continue

    # Temperature
    if msg.arbitration_id == 0x101:

        temp_value = int.from_bytes(
            msg.data[0:2],
            byteorder="big"
        )

        temperature = temp_value / 10

        topic = "factory/can/ot01/temperature"

        client.publish(topic, temperature)

        print(
            f"CAN 0x101 → Temperature: "
            f"{temperature} °C → MQTT: {topic}"
        )

    # Humidity
    elif msg.arbitration_id == 0x102:

        humidity = int.from_bytes(
            msg.data[0:2],
            byteorder="big"
        )

        topic = "factory/can/ot01/humidity"

        client.publish(topic, humidity)

        print(
            f"CAN 0x102 → Humidity: "
            f"{humidity}% → MQTT: {topic}"
        )
