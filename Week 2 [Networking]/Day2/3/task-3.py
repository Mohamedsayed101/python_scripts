# Write a script that scans the first 1000 ports of a given IP to see if they are open.
import socket

ip = input("Enter IP to check: ")
def scan(port,ip):
    s = socket.socket()
    s.settimeout(0.5)
    try:
        s.connect((ip, port))
        print(f"Port {port} is open")
    except:
        pass

for p in range(1, 1000):
    scan(p,ip)
