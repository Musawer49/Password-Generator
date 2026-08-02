import random
import string

while True:
    try:
        length = int(input("Enter the password length: "))

        if length <= 0:
            print("Password length must be greater than 0.")
        else:
            break

    except ValueError:
        print("Please enter a valid number.")

use_letters = input("Include letters? (y/n): ").lower() == "y"
use_digits = input("Include numbers? (y/n): ").lower() == "y"
use_symbols = input("Include symbols? (y/n): ").lower() == "y"

characters = ""

if use_letters:
    characters += string.ascii_letters

if use_digits:
    characters += string.digits

if use_symbols:
    characters += string.punctuation

if not characters:
    print("You must select at least one character type.")
    exit()
    
password = ""

for _ in range(length):
    password += random.choice(characters) 

print("\nGenerated Password:")
print(password)