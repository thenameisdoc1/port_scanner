import socket

target_host = "127.0.0.1"
port = 1

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(1)
result = sock.connect_ex((target_host, port))

if result == 0:
    print(f"Port {port} is open")
else:
    print(f"Port {port} is closed")

sock.close()
