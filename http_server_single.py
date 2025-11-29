import socket

# ============= CONFIG =============
HOST = '0.0.0.0'
PORT = 8080


# ============= HANDLE CLIENT =============
def handle_client(client_socket, client_address):
    print(f"[CONNECT] Client connected from {client_address}")

    # Terima request
    request = client_socket.recv(1024).decode()
    print("----- REQUEST HTTP -----")
    print(request)
    print("------------------------")

    # Parsing request (ambil path file)
    lines = request.splitlines()
    if len(lines) > 0:
        method, path, _ = lines[0].split()
        if path == "/":
            path = "/index.html"
    else:
        path = "/index.html"

    filename = path[1:]

    # Kirim response
    try:
        with open(filename, "rb") as f:
            content = f.read()

        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/html\r\n"
            f"Content-Length: {len(content)}\r\n"
            "Connection: close\r\n\r\n"
        ).encode() + content

    except FileNotFoundError:
        error_msg = b"<h1>404 Not Found</h1>"
        response = (
            "HTTP/1.1 404 Not Found\r\n"
            f"Content-Length: {len(error_msg)}\r\n"
            "Connection: close\r\n\r\n"
        ).encode() + error_msg

    # Kirim dan tutup
    client_socket.sendall(response)
    client_socket.close()
    print("[DISCONNECT] Client closed")


# ============= SERVER MAIN =============
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"[SERVER SINGLE] Listening on port {PORT}...")

# Terima SATU client
client_socket, client_address = server_socket.accept()

# Layani client
handle_client(client_socket, client_address)

# Tutup server
server_socket.close()
print("[SERVER] Closed")
