import socket
import math
import threading

def check_if_ports_open(target_host, ports):
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        try:
            result = sock.connect_ex((target_host, port))
            if result == 0:
                try:
                    name = socket.getservbyport(port)
                except OSError:
                    name = "unknown"
                print(f"Port {port} ({name}) is open")
            else:
                print(f"Port {port} is closed")
        finally:
            sock.close()

open_ports = []
def scan_range(host, start, end):
    for port in range(start, end):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        try:
            result = sock.connect_ex((host, port))
            if result == 0:
                open_ports.append(port)
        finally:
            sock.close()


h = "127.0.0.1"

# scan_range(h, 1, 65535)

splits = 100
threads = []
a = 0
for i in range(1, splits + 1):
    b = a + 1
    a = math.floor(i * (65535/splits))
    t = threading.Thread(target=scan_range, args=(h, b, a + 1))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

for p in sorted(open_ports):
    print(f"Port {p} is open")
print(f"splits: {splits}")
