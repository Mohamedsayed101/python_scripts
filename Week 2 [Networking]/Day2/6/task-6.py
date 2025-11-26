# Create a function that tells whether a given port is in the privileged range (0-1023)
def determine_port_in_privileged_range(port):
    if port >= 0 and port <= 1023:
        print("This port is in privileged range")

port = int(input("Enter port to check:"))
determine_port_in_privileged_range(port)        
