import socket
import ssl
import threading

# Server Configuration
HOST = '127.0.0.1'
PORT = 12345

# SSL Configuration
context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
context.load_cert_chain(certfile='cert.pem', keyfile='key.pem')

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"[+] Server listening on {HOST}:{PORT}")

clients = []

def broadcast(message, current_client):
    for client in clients:
        if client != current_client:
            try:
                client.send(message)
            except:
                client.close()
                clients.remove(client)

def handle_client(ssl_client, addr):
    print(f"[+] {addr} connected.")
    clients.append(ssl_client)
    while True:
        try:
            message = ssl_client.recv(1024)
            if not message:
                break
            print(f"[{addr}]: {message.decode()}")
            broadcast(message, ssl_client)
        except:
            break
    ssl_client.close()
    clients.remove(ssl_client)
    print(f"[-] {addr} disconnected.")

while True:
    client_socket, addr = server_socket.accept()
    ssl_client = context.wrap_socket(client_socket, server_side=True)
    thread = threading.Thread(target=handle_client, args=(ssl_client, addr))
    thread.start()