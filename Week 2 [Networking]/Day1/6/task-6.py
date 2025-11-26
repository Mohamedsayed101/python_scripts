# Generate a list of all possible IPs in a given subnet (192.168.1.0/24).

#
def Generate_ips(subnet):
    subnet_in_two_parts = subnet.split("/")
    
    no_range = 2**(32 -int(subnet_in_two_parts[1])) - 2 
    

    for i in range(1,no_range + 1):
        ip_net = subnet_in_two_parts[0].split(".")[:3]
        ip_net.append(str(i))
        print(".".join(ip_net))

Generate_ips("192.168.1.0/24")