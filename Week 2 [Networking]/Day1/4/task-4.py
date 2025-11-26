'''Write a function that checks if an IP belongs to a private network (192.168.x.x, 10.x.x.x,
etc.).'''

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

def check_private_net(ip):

    list_ip = ip.split(".")
    print(list_ip) 
    if len(list_ip) != 4 or not is_ip4(ip) : 
        print("this isn't ip")
        return
    if list_ip[0] == "192" :
        if list_ip[1] == "168" :
            print("Yes")
    elif list_ip[0] == "10":
        print("Yes")        
    else:
        print("No")
        

check_private_net("192.168.1.20")    