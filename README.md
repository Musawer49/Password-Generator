# Password Generator

A Python-based Password Generator that creates secure, customizable passwords. Users can choose the password length and decide whether to 
include letters, numbers, and symbols. The program also validates user input and provides password strength feedback.

## Features

- Generate random passwords
- Choose password length
- Include or exclude:
  - Letters
  - Numbers
  - Symbols
- Input validation for password length
- Validation for yes/no user input
- Warning for weak passwords
- Password strength indicator
- Generate multiple passwords without restarting the program
- Clean and organized code using functions

## Technologies Used

- Python 3
- random module
- string module

## Concepts Learned

During this project, I practiced:

- Functions
- Loops
- Conditional Statements
- Exception Handling (`try` / `except`)
- User Input Validation
- String Manipulation
- Lists
- Returning Multiple Values from Functions
- Code Refactoring
- Modular Programming

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Run:

```bash
python password_generator.py
```

Follow the prompts shown in the terminal.

## Example Output

Enter the password length: 12
Include letters? (y/n): y
Include numbers? (y/n): y
Include symbols? (y/n): y

========== Password Details ==========
Generated Password : A8#mQ2!xLp9@
Password Length    : 12
Contains Letters   : Yes
Contains Numbers   : Yes
Contains Symbols   : Yes
Password Strength  : Strong
======================================

## Project Structure

Password Generator/
│── password_generator.py
│── README.md

## Future Improvements

- Copy password directly to the clipboard
- Save generated passwords to an encrypted file
- Create a graphical user interface (GUI)
- Generate multiple passwords at once

## Author

**Musawer Ahmed**

Always learning Python by building real-world automation and scripting projects!
