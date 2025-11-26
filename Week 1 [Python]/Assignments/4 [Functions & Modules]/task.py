# 🔥 Level 4: Functions & Modules
# Topics: Function Definitions, Arguments, Return Values, Importing Modules
# Exercises:
# 1. Write a function that reverses a string.
# 2. Check if a password is strong (≥8 chars, includes number & special character).
# 3. Generate a random password of 12 characters.
# 4. Create an MD5 hash of a user-entered string using hashlib.
# 5. Check if an IP address is valid.
# 6. Generate random MAC addresses.
# 7. XOR encryption function.
# 8. Generate a random device ID using uuid.
# 9. Resolve a hostname to an IP address.
# 10. Extract all vowels from a string

# =============================================

#1
def reverse_str(string):
    return s[::-1]

print(reverse_str("super_hacker"))

#2
def is_strong_password(password):
    if len(password) < 8:
        return False
    
    has_digit = False
    has_symbol = False

    symbols = "!@#$%^&*(),.?\":{}|<>"

    for ch in password:
        if ch.isdigit():
            has_digit = True
        if ch in symbols:
            has_symbol = True

    return has_digit and has_symbol

password = input("Enter password: ")
print("Strong password:", is_strong_password(password))

#3
import random
import string

def random_password(length = 12):
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(chars) for _ in range(length))

print(random_password())

#4
# I get it form searching
import hashlib

text = input("Enter text to hash: ")
hash_object = hashlib.md5(text.encode())
print("MD5 Hash:", hash_object.hexdigest())

#5
# ip => [0-255].[0-255].[0-255].[0-255]
def is_valid_ip(ip):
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

ip = input("Enter IP address: ")
print("Valid IP:", is_valid_ip(ip))

#6
# mac => [0-ff].[0-ff].[0-ff].[0-ff].[0-ff].[0-ff].[0-ff]
import random

def random_mac():
    return ":".join(f"{random.randint(0, 255):02X}" for _ in range(6))

print(random_mac())

# 7
def xor_encrypt(text, key):
    return "".join(chr(ord(c) ^ key) for c in text)

message = "Hello"
key = 42

encrypted = xor_encrypt(message, key)
print("Encrypted:", encrypted)

decrypted = xor_encrypt(encrypted, key)
print("Decrypted:", decrypted)

# 8
# i know it form react knowledge
import uuid

device_id = uuid.uuid4()
print("Random Device ID:", device_id)

# 9
# I don't Know solution
import socket

hostname = input("Enter hostname: ")
try:
    ip = socket.gethostbyname(hostname)
    print("IP address:", ip)
except socket.gaierror:
    print("Hostname could not be resolved")

# 10
# I think this ex is repeat 
text = input("Enter text: ")
vowels = "aeiouAEIOU"
found = [char for char in text if char in vowels]
print("Vowels:", "".join(found))
