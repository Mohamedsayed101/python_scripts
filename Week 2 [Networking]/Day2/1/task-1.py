# Print a list of common ports and their corresponding services (e.g., 80 → HTTP).

services_port = {
    "HTTP": 80,
    "HTTPS": 443,
    "SMTP": 25,
    "FTP": 21,
    "SSH": 22,
    "DNS": 53,
    "TELNET": 23,
    "POP3": 110,
    "IMAP": 143,
    "RDP": 3389,
    "MYSQL": 3306
}

for service, port in services_port.items():
    print(f"{service} -> {port}")