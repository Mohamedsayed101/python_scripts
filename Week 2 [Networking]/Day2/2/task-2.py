# Write a function that checks if a given port number is valid (0-65535)
# 2 ** 16 => 0 -  65535

def check_ports(port):
    if int(port) >= 0 and int(port) <= 65535:
        print("This port is valid") 

check_ports("80")        