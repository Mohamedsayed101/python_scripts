#🔥 Level 1: Python Basics & Data Types
# Topics: Variables, Data Types, Strings, Numbers, Booleans, Input/Output
# Exercises:
# 1. Print "Hello, Hacker!" to the console.
# 2. Ask the user for their name and print "Welcome, [name]!".
# 3. Convert "1337" (string) to an integer and add 10.
# 4. Create a program that asks for two numbers and prints their sum, difference, product,
# and quotient.
# 5. Reverse the string "rekcah_repus" without using built-in functions.
# 6. Write a program that checks if a number is even or odd.
# 7. Create a variable that stores a boolean value and print it.
# 8. Convert the string "100101" to a decimal number.
# 9. Print "H4ck3r" with alternating uppercase and lowercase letters.
# 10. Replace all vowels in "P@ssw0rd" with "*".

#=============================================

# 1
print("Hello, Hacker!")

#2
name = input("Enter Your Name: ")
print("Welcome, ",name)

#3
result = int("1337") + 10
print(result)

#4
def calc(num1,num2):
    sum = num1 + num2
    print("Sum = ", sum)

    diff = num1 - num2
    print("difference = ",diff)

    multiple = num1 * num2
    print("Multiplication = ",multiple)

    division = num1 / num2
    print("Division = ",division)

num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

calc(num1,num2)

#5
print("".join(reversed("rekcah_repus")))

#6
def Even_or_Odd(num):
    if(num % 2 == 0):
        print("This number is even")
    else:
        print("This number is ood")

Even_or_Odd(int(input("Enter a number: ")))

#7
boolean_val = False
print(boolean_val)

#8
print(int("100101"))

#9
word = "H4ck3r"
result = ""

for i in word:
    if i.isalpha(): 
        if i.islower():
            result += i.upper()
        else:
            result += i.lower()
    else:
        result += i 

print(result)

#10
text = "P@ssw0rd"
vowels = "aeiouAEIOU"

for v in vowels:
    text = text.replace(v, "*")

print(text)
