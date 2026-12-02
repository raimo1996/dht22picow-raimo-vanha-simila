#luetaan mqqt viestejä
#tuodaan paho kirjasto
from paho.mqtt import client

#sivu ja aiheet
BROKER = "iot.research.hamk.fi"
TOPIC = "HAMK/Fo/DHT22/2604987/kosteus"
TOPIC2 = "HAMK/Fo/DHT22/2604987/lampotila"

#luetaan viestit
def on_connect(client, userdata, flags, reason_code, properties):
    print("Yhdistetty brokeriin")
    client.subscribe(TOPIC)
    client.subscribe(TOPIC2)
    
def on_message(client, userdata, msg):
    print("Aihe:", msg.topic)
    print("Viesti:", msg.payload.decode())



client = client.Client(client.CallbackAPIVersion.VERSION2)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, 1883, 60)

client.loop_forever()