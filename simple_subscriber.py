import json
import sqlite3
import paho.mqtt.client as mqtt
from datetime import datetime

BROKER = "localhost"
PORT = 1883
TOPIC = "moteur/capteurs"
DB_NAME = "capteurs.db"

# Création de la base avec un meilleur format de timestamp
conn = sqlite3.connect(DB_NAME)
conn.execute("""
    CREATE TABLE IF NOT EXISTS capteurs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME,  -- Changé en DATETIME
        temperature REAL,
        vibration REAL,
        rpm INTEGER
    )
""")
conn.commit()
conn.close()


def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())

    # S'assurer que le timestamp est au bon format
    timestamp = data['timestamp']

    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        INSERT INTO capteurs (timestamp, temperature, vibration, rpm)
        VALUES (?, ?, ?, ?)
    """, (timestamp, data['temperature'], data['vibration'], data['rpm']))
    conn.commit()
    conn.close()

    print(f" Reçu: {timestamp} | T={data['temperature']}°C | V={data['vibration']}mm/s | RPM={data['rpm']}")


client = mqtt.Client()
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.subscribe(TOPIC)

print(" En attente de données... (Ctrl+C pour arrêter)")
client.loop_forever()