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

    return characters, use_letters, use_digits, use_symbols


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

    print("\nGenerated Password:")
    print(password)

    again = input("\nGenerate another password? (y/n): ").lower()

    if again != "y":
        print("Goodbye!")
        break