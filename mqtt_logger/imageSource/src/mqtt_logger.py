import os
import paho.mqtt.client as mqtt
from datetime import datetime

# Connection parameters are hardcoded for now: the lab moves them to Barbara
BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "barbara/example"
LOG_FILE = "mqtt_messages.log"


def on_connect(client, userdata, flags, reason_code, properties=None):
    if not reason_code.is_failure:
        print(f"Connected to {BROKER}:{PORT}", flush=True)
        client.subscribe(TOPIC)
        print(f"Subscribed to {TOPIC}", flush=True)
    else:
        print(f"Connection error: {reason_code}", flush=True)


def on_message(client, userdata, msg):
    line = f"[{datetime.now().isoformat()}] {msg.topic}: {msg.payload.decode()}"
    print(line, flush=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, keepalive=60)
client.loop_forever()
