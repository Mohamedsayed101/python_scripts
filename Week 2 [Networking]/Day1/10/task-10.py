# Given two IPs, determine if they belong to the same subnet.

def determine_the_same_subnet(ip1,ip2 ,subnet):
    ip1_parts = ip1.split(".")
    ip2_parts = ip2.split(".")
    subnet_parts = subnet.split(".")

    # network add = ip & subnet

    ip_1_network_add,ip_2_network_add =[],[]

    for x, y in zip(ip1_parts, subnet_parts):
        ip_1_network_add.append(int(x) & int(y))
    
    for x, y in zip(ip2_parts, subnet_parts):
        ip_2_network_add.append(int(x) & int(y))

    if ip_1_network_add == ip_2_network_add:
        print("yes")

determine_the_same_subnet("10.0.7.4","10.0.5.3","255.255.0.0")
