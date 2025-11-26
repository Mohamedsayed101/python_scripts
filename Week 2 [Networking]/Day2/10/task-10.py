import socket
import threading

# List only known services for common ports
COMMON_SERVICES = {
    20:"FTP-DATA", 21:"FTP", 22:"SSH", 23:"TELNET", 25:"SMTP", 53:"DNS",
    67:"DHCP", 68:"DHCP", 69:"TFTP", 80:"HTTP", 88:"KERBEROS", 110:"POP3",
    111:"RPC", 119:"NNTP", 123:"NTP", 135:"MSRPC", 137:"NETBIOS", 138:"NETBIOS",
    139:"NETBIOS", 143:"IMAP", 161:"SNMP", 162:"SNMP", 389:"LDAP", 443:"HTTPS",
    445:"SMB", 514:"SYSLOG", 631:"CUPS", 873:"RSync", 993:"IMAPS", 995:"POP3S"
}

open_ports = []  # store results

def scan_port(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)  # faster scan
        result = s.connect_ex((ip, port))  # returns 0 if open
        if result == 0:
            service = COMMON_SERVICES.get(port, "Unknown Service")
            print(f"[OPEN] {port}/tcp --> {service}")
            open_ports.append((port, service))
        s.close()
    except:
        pass

def main():
    target = input("Enter Target IP/Domain: ")
    print("\n--- Scanning ports 1 - 1023 ---\n")

    threads = []
    for port in range(1, 1024):
        t = threading.Thread(target=scan_port, args=(target, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("\n--- Scan Complete ---")
    if open_ports:
        print("\nOpen Ports Found:")
        for p, s in open_ports:
            print(f"{p}/tcp --> {s}")
    else:
        print("No Open Ports Found")

if __name__ == "__main__":
    main()
