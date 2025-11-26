# Given an IP and subnet mask, calculate the network address and broadcast address

def det_net_add_and_broadcast_add(ip,subnet):
    subnet_parts = subnet.split(".")
    count = 0
    for part in subnet_parts :
        if part == "255" :
            count +=1
    print("Number of 255 =", count)

    ip_parts = ip.split(".")

    network = []
    broadcast = []

    # class A (255.0.0.0)
    if count == 1:
        # network address
        network.append(ip_parts[0])
        network += ["0", "0", "0"]

        # broadcast address
        broadcast.append(ip_parts[0])
        broadcast += ["255", "255", "255"]

    # class B (255.255.0.0)
    elif count == 2:
        network += ip_parts[:2]
        network += ["0", "0"]

        broadcast += ip_parts[:3]
        broadcast += ["255", "255"]

    # class C (255.255.255.0)
    elif count == 3:
        network += ip_parts[:3]
        network += ["0"]

        broadcast += ip_parts[:3]
        broadcast += ["255"]

    print("Network Address:  " + ".".join(network))
    print("Broadcast Address: " + ".".join(broadcast))

det_net_add_and_broadcast_add("192.168.1.25","255.255.255.0")
