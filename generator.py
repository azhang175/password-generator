import string
import secrets
import random

MIN_LENGTH = 8
RECOMMEND_LENGTH = 15
MAX_LENGTH = 64


# Function to ask the user if they want to include a certain character type in the password
def choosing_characters(char_type):
    while True:
        answer = str(input("Include " + char_type + "? (y/n) ")).lower().strip()
        if answer not in ('y', 'yes', 'n', 'no'):
            print("Please enter yes or no! ")
            continue
        break
    return answer

def yes_checker(response): 
    return response.startswith('y')

# Function to check the password length and let the use know why it is rejected
def length_checker(password_length):
    if password_length < MIN_LENGTH:
        return "too_short", (
            f"For safety reasons, it will not accept a password shorter than {MIN_LENGTH}.\n" 
            f"Password must be at least {MIN_LENGTH} characters long.\n"
        )

    if password_length > MAX_LENGTH:
        return "too_long", f"{password_length} is too long, must be {MAX_LENGTH} or less\n"

    if password_length < RECOMMEND_LENGTH:
        return "warning", (
            f"{password_length} is allowed, but {RECOMMEND_LENGTH} or more characters is recommended for stronger password.\n"
            f"Only use {password_length} if the site requires it.\n"
        )

    return "fine", "None"

def main():
    # Reject length that are too short or to long
    # Give a warning for lengths shorter than recommended but accepts it
    # Re-ask for the password length, if input is a non number or rejected
    while True:
        try:
            length = int(input("What is the password length? "))
        except ValueError:
            print("Please enter a number!\n")
            continue

        status, message = length_checker(length)

        if status in ("too_short", "too_long"):
            print(message)
            continue

        if status == "warning":
            print(message)
            
        break


    # Determine which characters are to be included in the password
    # Add required characters to the password
    while True:
        required_chars = []
        pool = ""

        lowercase = choosing_characters("lowercase")
        uppercase = choosing_characters("uppercase")
        digits = choosing_characters("digits")
        symbols = choosing_characters("symbols")
        
        if yes_checker(lowercase):
            pool += string.ascii_lowercase
            required_chars.append(secrets.choice(string.ascii_lowercase))

        if yes_checker(uppercase):
            pool += string.ascii_uppercase
            required_chars.append(secrets.choice(string.ascii_uppercase))

        if yes_checker(digits):
            pool += string.digits
            required_chars.append(secrets.choice(string.digits))

        if yes_checker(symbols):
            pool += string.punctuation
            required_chars.append(secrets.choice(string.punctuation))

        if len(pool) == 0:
            print("Please select at least one character type! ")
            continue

        break

    # an empty list
    password = []

    # repeat until it reach the remained number
    for _ in range(length - len(required_chars)):
        # add a character from pool to the list
        password.append(secrets.choice(pool))

    # Combine the new password with required characters
    password += required_chars
    secrets.SystemRandom().shuffle(password)
    password = ''.join(password)

    # print string
    print("Your password is: " + password)

if __name__ == "__main__":
    main()