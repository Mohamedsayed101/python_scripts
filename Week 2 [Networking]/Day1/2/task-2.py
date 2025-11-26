# Convert an IPv4 address from dotted-decimal to binary format.

# ipv4 => [0-255].[0-255].[0-255].[0-255]
# binary=> 11111111   11111111     00011110   01111101     
def ip4_to_binary(ip):
    list = []
    parts = ip.split(".")    
    for part in parts:
        num = int(part)
        print(num)
        binary = format(num, '08b')
        list.append(binary)
    
    print(' '.join(list))
     
ip = "192.168.1.1"
ip4_to_binary(ip)     