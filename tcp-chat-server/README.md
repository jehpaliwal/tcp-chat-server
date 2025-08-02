# Multi-Client TCP Chat Server

A simple command-line chat application built using Python, supporting multiple clients over TCP with basic SSL encryption.

## 🔧 Features
- Multiple clients can connect and chat simultaneously
- Messages are broadcast to all connected clients
- SSL encryption with `cert.pem` and `key.pem`
- Graceful exit with the `exit` command

## 💻 Technologies Used
- Python 3
- Sockets
- Threading
- SSL

## 🚀 How to Run

### Server
```bash
python server.py
