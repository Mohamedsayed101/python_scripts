# Write a function that determines the class of an IPv4 address (A, B, C, D, E)
'''
class A => 0 - 127
class B => 128 - 191
class C => 192 - 223
class D => 224 - 239
class E => 240 - 255
'''

def determine_category_ip(ip):
    ip_parts = list(map(int, ip.split(".")))

    if ip_parts[0] >= 0 and ip_parts[0] <= 127: print("A")
    elif ip_parts[0] >= 128 and ip_parts[0] <= 191: print("B")
    elif ip_parts[0] >= 192 and ip_parts[0] <= 223: print("C")
    elif ip_parts[0] >= 224 and ip_parts[0] <= 239: print("D")
    elif ip_parts[0] >= 240 and ip_parts[0] <= 255: print("E")

determine_category_ip("192.168.1.1")    