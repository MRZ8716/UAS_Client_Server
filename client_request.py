import socket

HOST = "127.0.0.1"
PORT = 8080

# Buat socket TCP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

# Kirim HTTP request
request = (
    "GET / HTTP/1.1\r\n"
    f"Host: {HOST}\r\n"
    "Connection: close\r\n"
    "\r\n"
)

client_socket.sendall(request.encode())

# Terima response dari server
response = b""

while True:
    data = client_socket.recv(1024)
    if not data:
        break
    response += data

# Tutup koneksi
client_socket.close()

# Tampilkan response
print("----- RESPONSE DARI SERVER -----")
print(response.decode(errors="ignore"))
print("--------------------------------")
