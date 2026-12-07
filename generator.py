import string
import secrets
import random

MIN_LENGTH = 8
RECOMMEND_LENGTH = 15
MAX_LENGTH = 64

def main():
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
            return "too_long", f"{password_length} is to long, must be {MAX_LENGTH} or less\n"
        
        if password_length < RECOMMEND_LENGTH:
            return "warning", (
                f"{password_length} is allowed, but {RECOMMEND_LENGTH} or more characters is recommended for stronger password.\n"
                f"Only use {password_length} if the site requires it.\n"
            )

        return "fine", "None"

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

        if status in ("warning"):
            print(message)
            
        break

    # start an empty string
    password = []

    # Determine which characters are to be included in the password
    while True:
        characters = ""
        lowercase = choosing_characters("lowercase")
        uppercase = choosing_characters("uppercase")
        digits = choosing_characters("digits")
        symbols = choosing_characters("symbols")
        
        if yes_checker(lowercase):
            characters += string.ascii_lowercase
            password.append(secrets.choice(string.ascii_lowercase))

        if yes_checker(uppercase):
            characters += string.ascii_uppercase
            character.append(secrets.choice(string.ascii_uppercase))

        if yes_checker(digits):
            characters += string.digits
            password.append(secrets.choice(string.digits))

        if yes_checker(symbols):
            characters += string.punctuation
            password.append(secrets.choice(string.punctuation))

        if len(characters) == 0:
            print("Please select at least one character type! ")
            continue
        break

    

    # # repeat until it reach to number
    for passwords in range(length - len(password)):
        #pick a random character
        #add character to string
        passwords ="".join(secrets.SystemRandom(characters))

    # print string
    print(passwords)

if __name__ == "__main__":
    main()


# if true pick a letter from a letter set with secrets.Systemrandom() set it a list
# if true pick a digits from a digit set with secrets.Systemrandom() join it into the list
# if ture pick a sysmbols from the puncations list join it to list
# length - list to fill up the rest of the list
# shuffle the list
# print the password