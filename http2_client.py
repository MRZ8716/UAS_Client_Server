import socket
import ssl
from h2.connection import H2Connection
from h2.config import H2Configuration

HOST = "localhost"
PORT = 8443

context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE
context.set_alpn_protocols(["h2"])

sock = socket.create_connection((HOST, PORT))
tls = context.wrap_socket(sock, server_hostname=HOST)

print("Negotiated protocol:", tls.selected_alpn_protocol())

h2 = H2Connection(config=H2Configuration(client_side=True))
h2.initiate_connection()
tls.sendall(h2.data_to_send())

# send request
headers = [
    (":method", "GET"),
    (":path", "/"),
    (":scheme", "https"),
    (":authority", HOST),
]
h2.send_headers(1, headers, end_stream=True)
tls.sendall(h2.data_to_send())

while True:
    data = tls.recv(65535)
    if not data:
        break
    events = h2.receive_data(data)
    for event in events:
        print(event)
