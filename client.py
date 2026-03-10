import socket
import threading

name = input("Enter your name: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5555))

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            if message == "NAME":
                client.send(name.encode())
            else:
                print(message)
        except:
            print("Error!")
            client.close()
            break

def write():
    while True:
        message = f"{name}: {input('')}"
        client.send(message.encode())

threading.Thread(target=receive).start()
threading.Thread(target=write).start()