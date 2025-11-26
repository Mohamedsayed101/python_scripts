import socket
import threading

ip = input("Enter IP to scan: ")

def scan_port(port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    # connect_ex returns 0 if the port is open
    if sock.connect_ex((ip, port)) == 0:
        print(f"[OPEN] Port {port}")
    sock.close()

print("\nScanning ports...\n")

def fast_scan():
    threads = []
    for port in range(1, 1024 + 1):
        t = threading.Thread(target=scan_port, args=(port,))
        threads.append(t)
        t.start()

    for thread in threads:
        thread.join()

fast_scan()

