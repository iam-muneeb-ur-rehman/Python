"""Send a UDP message to yourself."""

import socket

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

with receiver, sender:
    receiver.bind(("127.0.0.1", 0))
    sender.sendto(b"temperature 24.5", receiver.getsockname())
    message, address = receiver.recvfrom(1024)
    print(message.decode(), "from", address[0])
