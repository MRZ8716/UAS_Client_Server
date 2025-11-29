import socket
import ssl
from h2.config import H2Configuration
from h2.connection import H2Connection
from h2.events import RequestReceived, DataReceived

HOST = '0.0.0.0'
PORT = 8443

# SSL context (HTTP/2 TIDAK BERJALAN TANPA TLS di browser)
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain("cert.pem", "key.pem")

# FORCE HTTP/2
context.set_alpn_protocols(["h2"])

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind((HOST, PORT))
sock.listen(5)

print("[HTTP/2] Listening on port", PORT)

while True:
    conn, addr = sock.accept()
    tls_conn = context.wrap_socket(conn, server_side=True)
    print("[CLIENT]", addr)

    h2_conn = H2Connection(config=H2Configuration(client_side=False))
    h2_conn.initiate_connection()
    tls_conn.sendall(h2_conn.data_to_send())

    while True:
        data = tls_conn.recv(65535)
        if not data:
            break

        events = h2_conn.receive_data(data)

        for event in events:
            if isinstance(event, RequestReceived):

                headers = event.headers
                stream_id = event.stream_id

                response_headers = [
                    (':status', '200'),
                    ('content-type', 'text/html'),
                ]

                h2_conn.send_headers(stream_id, response_headers)

                body = b"<h1>Hello HTTP/2</h1>"
                h2_conn.send_data(stream_id, body, end_stream=True)

        tls_conn.sendall(h2_conn.data_to_send())

    tls_conn.close()
