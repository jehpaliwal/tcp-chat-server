import socket
import ssl
import threading

# Prompt the user to enter their name
name = input("Enter your name: ")

# Server details
HOST = '127.0.0.1'
PORT = 12345

# SSL context setup
context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

# Create socket and wrap with SSL
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
secure_socket = context.wrap_socket(client_socket, server_hostname=HOST)
secure_socket.connect((HOST, PORT))

print("Connected to chat securely. Type your message below.\nType 'exit' to leave.\n")

# Send join notification
secure_socket.send(f"{name} has joined the chat.".encode('utf-8'))

# Receive thread
def receive():
    while True:
        try:
            message = secure_socket.recv(1024).decode('utf-8')
            if message:
                print(message)
        except:
            print("Disconnected from server.")
            break

# Send thread
def write():
    while True:
        message = input("")
        if message.lower() == 'exit':
            secure_socket.send(f"{name} has left the chat.".encode('utf-8'))
            secure_socket.close()
            break
        secure_socket.send(f"{name}: {message}".encode('utf-8'))

# Start threads
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()