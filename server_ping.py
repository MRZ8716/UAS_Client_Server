import socket
import random

# Konfigurasi server
HOST = ""
PORT = 12000

# Buat socket UDP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

print("UDP Ping Server running on port", PORT)

while True:
    message, client_address = server_socket.recvfrom(1024)

    # Simulasi packet loss (30%)
    if random.random() < 0.3:
        print("Packet LOST from", client_address)
        continue

    print("Received:", message.decode(), "from", client_address)

    # Balas ke client (PONG)
    response = "PONG"
    server_socket.sendto(response.encode(), client_address)
