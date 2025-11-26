import socket
import random

ip = input("Enter IP to check: ")

def scan(port, ip):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    try:
        s.connect((ip, port))
        s.close()
        return True
    except:
        return False

found = set()   

while len(found) < 5:
    port = random.randint(1024, 65535)
    if port not in found:
        if scan(port, ip):
            print(f"Port {port} is Open")
            found.add(port)
