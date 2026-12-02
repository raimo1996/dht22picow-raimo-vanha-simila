# dht mittarin testaus

#tuodaan tarvittavat kirjastot
import dht
import machine
import time
import network
import socket
from umqtt.simple import MQTTClient
from focar import ledi
SSID = "raimos26"
PASSWORD = "22061996"

#yhdistetään nettiin
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

print("Yhdistetään verkkoon…")
while not wlan.isconnected():
    time.sleep(1)

ip = wlan.ifconfig()[0]
print("IP-osoite:", ip)


#yhdistetään mqqt brokeriin
client = MQTTClient(
b"picow",
"iot.research.hamk.fi")

#sensori muuttuja
sensor = dht.DHT22(machine.Pin(21))

#luodaan serveri
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)

print ("http serveri päällä")
while True:
    conn, addr = server.accept()
    request = conn.recv(1024).decode()
    #tehdään mittaus
    sensor.measure()
    uusikosteus = sensor.humidity()
    uusilampotila = sensor.temperature()

    if "GET /DHT/on" in request:
        ledi()
        print("lähetetty mqtt")
        #lähetetään mqqt viesti
        client.connect()
        client.publish(
            b"HAMK/Fo/DHT22/2604987/kosteus",
            str(uusikosteus)
            )
        client.publish(
            b"HAMK/Fo/DHT22/2604987/lampotila",
            str(uusilampotila)
            )
        client.disconnect()
    
    else:
        print("lämpötila: ",uusilampotila,",""celsiusta","kosteus: ",uusikosteus,"%")


    html = """
 <html>
   <body>
    <h1>Pico W</h1>
    <p>IP address: """ + ip + """</p>
    <p><a href="/DHT/on"><button>DHT on</button></a></p>
   </body>
 </html>
    """
    conn.send("HTTP/1.1 200 OK\r\n")
    conn.send("Content-Type: text/html\r\n\r\n")
    conn.send(html)
    conn.close()

    time.sleep(10)
