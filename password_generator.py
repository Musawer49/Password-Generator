import random
import string

def generate_password(length, characters):
    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password

while True: 
    while True:
        try:
            length = int(input("Enter the password length: "))

            if length <= 0:
                print("Password length must be greater than 0.")

            elif length < 8:
                print("Warning: Passwords shorter than 8 characters are considered weak.")
                break

            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    def get_characters():
        use_letters = input("Include letters? (y/n): ").lower() == "y"
        use_digits = input("Include numbers? (y/n): ").lower() == "y"
        use_symbols = input("Include symbols? (y/n): ").lower() == "y"

    characters = ""

    if get_characters():
        characters += string.ascii_letters

    if get_characters():
        characters += string.digits

    if get_characters():
        characters += string.punctuation

    if not characters:
        print("You must select at least one character type.")
        exit()
    
    password = generate_password(length, characters) 

    print("\nGenerated Password:")
    print(password)

    again = input("\nGenerate another password? (y/n): ").lower()

    if again != "y":
        print("Goodbye!")
        break