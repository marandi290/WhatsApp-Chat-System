# Simple WhatsApp Chat Application (Socket Programming)

## Project Overview
This project implements a simple WhatsApp-like chat application using socket programming in Python. The application follows a client-server architecture where multiple clients can connect to a central server and communicate with each other in real time.

The server manages all client connections and broadcasts messages to every connected user.

---

## Objectives

- Understand socket programming
- Implement client-server communication
- Enable real-time messaging
- Handle multiple clients simultaneously
- Learn multithreading in networking applications

---

## Technologies Used

- Programming Language: Python
- Networking: TCP Socket Programming
- Concurrency: Multithreading
- Protocol: Transmission Control Protocol (TCP)

---


### Workflow

1. The server starts and waits for client connections.
2. Clients connect to the server using the server IP and port.
3. Each client provides a username.
4. When a client sends a message:
   - The server receives the message.
   - The server broadcasts the message to all connected clients.
5. All clients receive and display the message.

---
## How to Run the Application

### Step 1: Start the Server

```bash
python server.py
```
### Step 2: Client

```bash
python client.py
```