# 🔥 Level 2: Control Flow & Loops
# Topics: If-else, For loops, While loops, Logical Operators
# Exercises:
# 1. Write a script that asks for a password and only allows access if it matches "s3cr3t".
# 2. Print all numbers from 1 to 100 except numbers divisible by 4.
# 3. Print every 4-digit PIN code (0000–9999).
# 4. Check if a given year is a leap year.
# 5. Find prime numbers between 1 and 100.
# 6. Simulate a login system that locks after 3 failed attempts.
# 7. Create a number guessing game.
# 8. Print numbers 1-100, replacing multiples of 3 with "Fizz", 5 with "Buzz", both with
# "FizzBuzz".
# 9. Continuously ask for a password until the correct one is entered.
# 10. Check if a string is a palindrome

#=============================

#1
password = input('Enter Password: ')

if password == "s3cr3t" :
    print("allow to access")

#2
for i in range(101):
    if i % 4 == 0:
        continue
    print(i)    

#3
for a in range(10):
    for b in range(10):
        for c in range(10):
            for d in range(10):
                print(f"{a}{b}{c}{d}")

#4

# A year that is divisible by 4 but not by 100, or divisible by 400, is considered a leap year.
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

#5
for num in range(2, 101):
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")

#6
correct_password = "1234"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    password = input("Enter password: ")
    if password == correct_password:
        print("Login successful")
        break
    else:
        attempts += 1
        print(f"Wrong password, attempts left: {max_attempts - attempts}")
else:
    print("Account locked")

#7
import random

number = random.randint(1, 20)
guess = None

while guess != number:
    guess = int(input("Guess a number between 1-20: "))
    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("Congratulations,you guessed it")

#8
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

#9
correct_password = "abc123"
password = ""

while password != correct_password:
    password = input("Enter password: ")

print("Access granted")

#10
text = input("Enter a string: ")
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")


   