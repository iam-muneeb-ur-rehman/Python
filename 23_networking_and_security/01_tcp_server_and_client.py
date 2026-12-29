"""A tiny TCP server and client on your own computer."""

import socket
import threading


def serve(server):
    connection, _ = server.accept()
    with connection:
        connection.sendall(connection.recv(1024).upper())


with socket.create_server(("127.0.0.1", 0)) as server:  # port 0 means any free port
    threading.Thread(target=serve, args=(server,)).start()
    with socket.create_connection(server.getsockname()) as client:
        client.sendall(b"hello server")
        print(client.recv(1024).decode())
