import time
import random
import paho.mqtt.client as mqtt

# MQTT Broker
BROKER = "localhost"
PORT = 1883

# MQTT Topics
TEMP_TOPIC = "factory/ot01/temperature"
HUMIDITY_TOPIC = "factory/ot01/humidity"
COMMAND_TOPIC = "factory/ot01/command"

# OT-01 state
running = True


def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to MQTT Broker")
    print("OT-01 subscribing to:", COMMAND_TOPIC)

    client.subscribe(COMMAND_TOPIC)


def on_message(client, userdata, msg):
    global running

    command = msg.payload.decode().strip().upper()

    print(f"Command received: {command}")

    if command == "START(PC-02)":
        running = True
        print("OT-01 status: RUNNING")

    elif command == "STOP(PC-02)":
        running = False
        print("OT-01 status: STOPPED")

    else:
        print("Unknown command")


# Create MQTT client
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="OT-01"
)

# Register callbacks
client.on_connect = on_connect
client.on_message = on_message

# Connect to Mosquitto
client.connect(BROKER, PORT, 60)

# Start MQTT network loop
client.loop_start()

print("================================")
print("      OT-01 MQTT DEVICE")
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
    print("\nStopping OT-01...")

finally:
    client.loop_stop()
    client.disconnect()
    print("OT-01 disconnected from MQTT Broker")
