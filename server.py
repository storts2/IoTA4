import socket
import json

HOST = "localhost"
PORT = 5000

server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server_socket.bind((HOST, PORT))

server_socket.listen()

print("Server is running...")
print("Waiting for a client...")

client_socket, client_address = server_socket.accept()

print("Client connected:", client_address)

readings = []

while True:

    data = client_socket.recv(1024)

    message = data.decode()

    data_dictionary = json.loads(message)

    if data_dictionary["water_level"].lower() == "exit":

        reply = "Connection closed by server."

        client_socket.sendall(
            reply.encode()
        )

        break

    water_level = int(data_dictionary["water_level"])

    if (water_level < 0 or water_level > 100 ):
        reply = "Invalid numeric input, try again."
        
        client_socket.sendall(
            reply.encode()
        )
        
    else:

        if water_level < 20:
            status = "LOW"
        elif water_level <= 85:
            status = "NORMAL"
        elif water_level > 85:
            status = "HIGH"

        readings.append(water_level);

        if water_level < 20:
            alert = "Water level is too low"
        elif water_level > 90:
            alert = "Tank may overflow"
        else:
            alert = "None"

        if (len(readings) == 1):
            trend = "FIRST READING"
        else:
            difference = readings[len(readings) - 1] - readings[len(readings) - 2]

            if difference > 2:
                trend = "FILLING"
            elif difference < -2:
                trend = "DRAINING"
            else:
                trend = "STABLE"

            alert_difference = readings[len(readings) - 2] - readings[len(readings) - 1]

            if alert_difference >= 15:
                alert = "Sudden water loss detected"

            if (len(readings) >= 3):
                if readings[len(readings) - 3] > readings[len(readings) - 2] and readings[len(readings) - 2] > readings[len(readings) - 1]:
                    alert = "Possible leak detected"

        reply = f"Level: {water_level} | Status: {status} | Trend: {trend} | Alert: {alert}"

        print(reply)

        client_socket.sendall(
            reply.encode()
        )

client_socket.close()
server_socket.close()

print("Server stopped.")