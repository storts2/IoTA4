import socket
import json

DEVICE_ID = "192.168.56.1"

HOST = "localhost"
PORT = 5000

client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

client_socket.connect((HOST, PORT))

print("Connected to the server!")

while True:

    waterLevel = input("Enter water level or EXIT: ")

    message = {
        "device_id": DEVICE_ID,
        "water_level": waterLevel
    }

    jsonMessage = json.dumps(message)

    client_socket.sendall(
        jsonMessage.encode()
    )

    data = client_socket.recv(1024)

    reply = data.decode()

    print(reply)

    if waterLevel == "EXIT":
        break

client_socket.close()

print("Client stopped.")