# Write a Python script that validates whether a given IP address is IPv4 or IPv6.

# ipv4 vs ipv6

# ipv6 => []:[]:[]:[]:[]:[]

# ipv4 => [0-255].[0-255].[0-255].[0-255]
def is_ip4(ip):
    if '.' not in ip: return False
    parts = ip.split(".")
    
    if len(parts) != 4:  
        return False
    
    for part in parts:
        if not part.isdigit():      
            return False
        num = int(part)
        if num < 0 or num > 255:    
            return False
    return True

def is_ip6(ip):
    if ':' not in ip:
        return False
    parts = ip.split(":")
    
    if len(parts) != 8: 
        return False
    
    for part in parts:
        if len(part) == 0 or len(part) > 4: 
            return False
        try:
            num = int(part, 16) 
        except ValueError:
            return False
    return True


ip = input("Enter your ip: ")

if(is_ip4(ip)): print("ip4")    
elif(is_ip6(ip)): print("ip6")
else:print("this is not valid ip")    
