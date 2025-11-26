import socket
import threading

ip = input("Enter IP to scan: ")

def scan_port(port):
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_sock.settimeout(0.5)
    try:
        udp_sock.sendto(b"test", (ip, port))
        data, addr = udp_sock.recvfrom(1024)
        print(f"[UDP] Port {port}")
    except:
        pass
    finally:
        udp_sock.close()

def fast_scan():
    print("\nScanning UDP ports...\n")
    threads = []
    for port in range(1, 1025):
        t = threading.Thread(target=scan_port, args=(port,))
        threads.append(t)
        t.start()

    for thread in threads:
        thread.join()

fast_scan()
