# 🔥 Level 3: Lists, Tuples, and Dictionaries
# Topics: Indexing, Iteration, Dictionary Lookups
# Exercises:
# 1. Create a list of 10 hacker tools: ["Nmap", "Metasploit", "Wireshark", "Burp Suite",
# "JohnTheRipper", ...]
# 2. Print the 3rd item in the list.
# 3. Create a dictionary of HTTP status codes (e.g., {200: "OK", 404: "Not Found"}).
# 4. Count how many times each letter appears in a string.
# 5. Sort a list of random numbers without using .sort().
# 6. Store ports and services in a dictionary and allow user queries.
# 7. Function to remove duplicates from a list.
# 8. Convert a list into a comma-separated string.
# 9. Find the longest word in a list.
# 10. Given a dictionary of usernames and passwords, print the password for a given
# username.

# ===============================

# 1

# I was known only 5 form it but all i don't know
tools = ["Nmap", "Metasploit", "Wireshark", "Burp Suite", "JohnTheRipper",
         "Aircrack-ng", "Hydra", "SQLmap", "Nikto", "Maltego"]

#2
print(tools[2])

#3
HTTP_Status = {
    200:"OK",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    500: "Internal Server Error"
}

#4
text = input("Enter text: ")
count = {}

for char in text:
    if char in count:
        count[char] += 1
    else:
        count[char] = 1

print(count)

#5
# by using bubble sort algo
nums = [5, 2, 9, 1, 7, 3]

for i in range(len(nums)):
    for j in range(len(nums) - 1):
        if nums[j] > nums[j + 1]:
            nums[j], nums[j + 1] = nums[j + 1], nums[j]

print(nums)

#6
ports = {
    21: "FTP",
    22: "SSH",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL"
}

port = int(input("Enter a port number: "))

if port in ports:
    print("Service:", ports[port])
else:
    print("Unknown port")

#7
# set make list unique
def remove_duplicates(lst):
    return list(set(lst))

print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))

#8
hackers = ["root", "admin", "sys", "ghost"]
result = ", ".join(hackers)

print(result)

#9
words = ["exploit", "cybersecurity", "hack", "malware","GhstHntr"]

longest = max(words, key = len)
print(longest)

#10
users = {
    "admin": "root123",
    "guest": "guest",
    "hacker": "l33tpass",
    "user": "pass123"
}

name = input("Enter username: ")

if name in users:
    print("Password:", users[name])
else:
    print("User not found!")


