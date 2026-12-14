import socket

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
    server.bind(("127.0.0.1", 8000))
    print("UDP server listening on port 8000")

    while True:
        data, client_address = server.recvfrom(65535)
        with open("received_data.csv", "w", encoding="utf-8", newline="") as file:
            file.write(data.decode("utf-8"))
        server.sendto(b"Data received successfully", client_address)