import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5555))
server.listen()

clients = []
names = []

def broadcast(message):
    for client in clients:
        client.send(message)

def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            name = names[index]
            broadcast(f"{name} left the chat".encode())
            names.remove(name)
            break

def receive():
    print("Server is running...")
    while True:
        client, address = server.accept()
        print("Connected with", str(address))

        client.send("NAME".encode())
        name = client.recv(1024).decode()

        names.append(name)
        clients.append(client)

        print(name + " joined")

        broadcast(f"{name} joined the chat".encode())

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

receive()