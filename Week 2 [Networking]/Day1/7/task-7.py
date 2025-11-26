#  Create a script that checks if an IP is reachable by pinging it

""" ping is a tool that use to ICMP Echo Request ,if devices send ICMP Echo Reply then This IP is reachable """

import os
import platform

ip = "8.8.8.8"  

# =========== Explain idea of solution
'''  we check type of Operation sys to determine -n 1 (Win) or -c 1 (others) then we collection response and valid it '''
#=============

param = "-n 1" if platform.system().lower() == "windows" else "-c 1"

response = os.system(f"ping {param} {ip}")

if response == 0:
    print(f"{ip} is reachable")
else:
    print(f"{ip} is NOT reachable")
