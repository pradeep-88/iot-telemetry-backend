import threading
import json
import os
import paho.mqtt.client as mqtt
from .db import SessionLocal
from . import crud
from dotenv import load_dotenv

load_dotenv()

BROKER = os.getenv("MQTT_BROKER_HOST", "mqtt")
PORT = int(os.getenv("MQTT_BROKER_PORT", "1883"))

client = mqtt.Client()

def on_connect(client, userdata, flags, rc):
    print("MQTT connected", rc)
    client.subscribe("devices/+/telemetry")

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
    except Exception as e:
        print("Invalid JSON:", e)
        return

    device_id = msg.topic.split("/")[1]

    db = SessionLocal()
    try:
        device = crud.get_device_by_device_id(db, device_id)
        if not device:
            print("Device not registered:", device_id)
            return

        crud.create_telemetry(db, device, payload)
    finally:
        db.close()

def start_mqtt():
    def run():
        try:
            client.on_connect = on_connect
            client.on_message = on_message
            client.connect(BROKER, PORT)
            client.loop_forever()
        except Exception as e:
            print("MQTT consumer error:", e)

    threading.Thread(target=run, daemon=True).start()
