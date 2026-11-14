import paho.mqtt.client as mqtt
import time
import random

BROKER = "localhost"
PORT = 1883

TEMP_TOPIC = "factory/ot02/temperature"
HUMIDITY_TOPIC = "factory/ot02/humidity"
COMMAND_TOPIC = "factory/ot02/command"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("OT-02 connected to MQTT broker")
        client.subscribe(COMMAND_TOPIC)
        print("Subscribed to:", COMMAND_TOPIC)
    else:
        print("Connection failed:", rc)

def on_message(client, userdata, msg):
    command = msg.payload.decode()
    print("Command received:", command)

client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

client.loop_start()

try:
    while True:
        temperature = round(random.uniform(28.0, 32.0), 1)
        humidity = random.randint(55, 70)

        client.publish(TEMP_TOPIC, temperature)
        client.publish(HUMIDITY_TOPIC, humidity)

        print(
            f"OT-02 | Temperature: {temperature} °C | "
            f"Humidity: {humidity}%"
        )

        time.sleep(5)

except KeyboardInterrupt:
    print("\nOT-02 stopped")

finally:
    client.loop_stop()
    client.disconnect()
import time
import random
import paho.mqtt.client as mqtt

# MQTT Broker
BROKER = "localhost"
PORT = 1883

# MQTT Topics
TEMP_TOPIC = "factory/ot02/temperature"
HUMIDITY_TOPIC = "factory/ot02/humidity"
COMMAND_TOPIC = "factory/ot02/command"

# OT-02 state
running = True


def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to MQTT Broker")
    print("OT-02 subscribing to:", COMMAND_TOPIC)

    client.subscribe(COMMAND_TOPIC)


def on_message(client, userdata, msg):
    global running

    command = msg.payload.decode().strip().upper()

    print(f"Command received: {command}")

    if command == "START(PC-01)":
        running = True
        print("OT-02 status: RUNNING")

    elif command == "STOP(PC-01)":
        running = False
        print("OT-02 status: STOPPED")

    else:
        print("Unknown command")


# Create MQTT client
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="OT-02"
)

# Register callbacks
client.on_connect = on_connect
client.on_message = on_message

# Connect to Mosquitto
client.connect(BROKER, PORT, 60)

# Start MQTT network loop
client.loop_start()

print("================================")
print("      OT-02 MQTT DEVICE")
print("================================")
print("Broker :", BROKER)
print("Port   :", PORT)
print("Status : RUNNING")
print("================================")

try:
    while True:

        if running:
            # Simulated sensor values
            temperature = round(random.uniform(25.0, 35.0), 1)
            humidity = random.randint(50, 75)

            # Publish temperature
            client.publish(
                TEMP_TOPIC,
                str(temperature)
            )

            # Publish humidity
            client.publish(
                HUMIDITY_TOPIC,
                str(humidity)
            )

            print(
                f"Published -> Temperature: {temperature} °C | "
                f"Humidity: {humidity} %"
            )

        time.sleep(5)

except KeyboardInterrupt:
    print("\nStopping OT-02...")

finally:
    client.loop_stop()
    client.disconnect()
    print("OT-02 disconnected from MQTT Broker")
