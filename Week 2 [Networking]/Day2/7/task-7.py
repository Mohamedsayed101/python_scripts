# import socket

# def listen(ip = "127.0.0.1"):
#     for port in range(1, 65535):
#         s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#         s.settimeout(0.5)
        
#         result = s.connect_ex((ip, port))
#         if result == 0:
#             print(f"{port} is Listening")
        
#         s.close()

# listen()

# ==================================================
# this is a fast way with threading lib

import socket
import threading

ip = "127.0.0.1"

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)

    if s.connect_ex((ip, port)) == 0:
        print(f"[Open] {port} is Listening")
    s.close()

def fast_scan():
    threads = []
    for port in range(1, 65535):
        t = threading.Thread(target=scan_port, args=(port,))
        threads.append(t)
        t.start()

    for thread in threads:
        thread.join()

fast_scan()

