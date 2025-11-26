import re

ipv4_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'

with open("ips.txt", "r", encoding="utf-8") as f:
    content = f.read()

ips = re.findall(ipv4_pattern, content)

for ip in ips:
    print(ip)
