import socket

ip = input("Enter IP to check: ")
port = int(input("Enter Port to check: "))

def detect_protocol(ip, port):

    # Try TCP 
    tcp_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    tcp_sock.settimeout(0.5)
    
    try:
        result = tcp_sock.connect_ex((ip, port))
        if result == 0:
            print(f"{port} uses TCP")
            return
    except:
        pass
    finally:
        tcp_sock.close()
                           
    # Try UDP 
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_sock.settimeout(0.5)
    try:
        udp_sock.sendto(b"test", (ip, port))
        data, addr = udp_sock.recvfrom(1024)
        print(f"{port} uses UDP")
        return
    except:
        print("Cannot confirm UDP (may be closed or filtered)")
    finally:
        udp_sock.close()


detect_protocol(ip, port)
