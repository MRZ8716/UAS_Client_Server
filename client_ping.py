import socket
import time

# Server tujuan
SERVER_IP = "127.0.0.1"
SERVER_PORT = 12000

# Buat socket UDP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Client hanya menunggu maksimal 1 detik
client_socket.settimeout(1)

print("UDP Ping Client running...\n")

for i in range(1, 11):

    message = f"PING {i} {time.time()}"

    try:
        # Catat waktu kirim
        time_sent = time.time()
        client_socket.sendto(message.encode(), (SERVER_IP, SERVER_PORT))

        # Tunggu balasan max 1 detik
        reply, addr = client_socket.recvfrom(1024)

        # Hitung RTT
        time_received = time.time()
        rtt = (time_received - time_sent) * 1000

        print(f"Ping {i}: Reply from {addr}, RTT = {rtt:.2f} ms")

    except socket.timeout:
        print(f"Ping {i}: Request timed out (Packet Lost)")

# Tutup socket
client_socket.close()
print("\nPing completed.")
