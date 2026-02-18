import random
import time
import json
import paho.mqtt.client as mqtt
from datetime import datetime

BROKER = "localhost"
PORT = 1883
TOPIC = "moteur/capteurs"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

while True:
    # Format ISO 8601 complet avec millisecondes
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

    data = {
        "timestamp": timestamp,
        "temperature": round(random.uniform(35.0, 65.0), 1),
        "vibration": round(random.uniform(0.1, 2.5), 2),
        "rpm": random.randint(800, 1500)
    }

    client.publish(TOPIC, json.dumps(data))
    print(f" Envoyé: {data['timestamp']} | T={data['temperature']}°C | V={data['vibration']}mm/s | RPM={data['rpm']}")
    time.sleep(1)