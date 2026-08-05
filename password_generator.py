import random
import string


def generate_password(length, characters, use_letters, use_digits, use_symbols):
    password = []

    if use_letters:
        password.append(random.choice(string.ascii_letters))

    if use_digits:
        password.append(random.choice(string.digits))

    if use_symbols:
        password.append(random.choice(string.punctuation))

    while len(password) < length:
        password.append(random.choice(characters))

    random.shuffle(password)

    return "".join(password)


def get_characters():
    use_letters = get_yes_no("Include letters? (y/n): ")
    use_digits = get_yes_no("Include numbers? (y/n): ")
    use_symbols = get_yes_no("Include symbols? (y/n): ")

    characters = ""

    if use_letters:
        characters += string.ascii_letters

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    return characters, use_letters, use_digits, use_symbols

def get_yes_no(prompt):
    while True:
        choice = input(prompt).lower()

        if choice == "y":
            return True
        elif choice == "n":
            return False
        else:
            print("Please enter only 'y' or 'n'.")

def password_strength(length):
    if length < 8:
        return "Weak"
    elif length < 12:
        return "Medium"
    else:
        return "Strong"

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

    characters = characters, use_letters, use_digits, use_symbols = get_characters()

    if not characters:
        print("You must select at least one character type.")
        continue

    password = generate_password(length, characters, use_letters, use_digits, use_symbols)

    print("\n========== Password Details ==========")
    print(f"Generated Password : {password}")
    print(f"Password Length    : {length}")
    print(f"Contains Letters   : {'Yes' if use_letters else 'No'}")
    print(f"Contains Numbers   : {'Yes' if use_digits else 'No'}")
    print(f"Contains Symbols   : {'Yes' if use_symbols else 'No'}")
    print(f"Password Strength  : {password_strength(length)}")
    print("======================================")

    again = input("\nGenerate another password? (y/n): ").lower()

    if again != "y":
        print("Goodbye!")
        break