# Convert an IPv6 address to its compressed and expanded forms.

# IPv6 => [0-ffff]:[0-ffff]:[0-ffff]:[0-ffff]:[0-ffff]:[0-ffff]:[0-ffff]:[0-ffff]

def expanded(ip):
    # 2001:db8::ff00:42:8329
    ip_parts = ip.split(":") 
    t_length = len(ip_parts)
    remain = 8 - t_length + 1
    print(ip_parts)
    # print(len(ip_parts[2]))
    
    empty,i = 0,0 
    for p in ip_parts:
        if len(p) == 0: 
            empty +=1
            ip_parts.remove(p)
        elif len(p) < 4 :
            ip_parts[i] = ip_parts[i].zfill(4)
        i += 1    
    else:
        new_ip = ip_parts[:empty + 1]
        for i in range(1,remain + 1 ):
            new_ip.append("0000")
        new_ip += ip_parts[empty + 1:]

        print('.'.join(new_ip))

expanded("2001:db8::ff00:42:8329")

# ==================================

def compressed(ip):
    # 2001:0db8:0000:0000:0000:ff00:0042:8329
    # 2001:db8::ff00:42:8329
    ip_parts = ip.split(":")
    i = 0 
    j = []
    for p in ip_parts:
        if int(p, 16) == 0:
            j.append(i)

        ip_parts[i] = ip_parts[i].lstrip("0") or "0"    
        i += 1
 
    new_ip = ip_parts[:j[0]]+[""]+ ip_parts [j[len(j) - 1] + 1:]
    print(j)
    print(new_ip)

    print(":".join(new_ip))
compressed("2001:0db8:0000:0000:0000:ff00:0042:8329")

