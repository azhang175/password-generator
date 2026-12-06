import string
import secrets
import time

MIN_LENGTH = 8
RECOMMEND_LENGTH = 15
MAX_LENGTH = 64

#Function to ask the user if they want to include a certain character type in the password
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

def length_checker(password_length):
    if password_length < MIN_LENGTH:
        return "too_short", (
             f"For safety reasons, it will not accept a password shorter than {MIN_LENGTH}.\n" 
             f"Password must be at least {MIN_LENGTH} characters long.\n"
        )
    
    if password_length > MAX_LENGTH:
        return "too_long", f"{password_length} is to long, recommended {MAX_LENGTH} or less"
    
    if password_length < RECOMMEND_LENGTH:
        return "warning", (
            f"{password_length} is allowed, but {RECOMMEND_LENGTH} or more characters is recommend for stronger password.\n"
            f"Only use {password_length} if the site requires.\n"
        )

    if password_length > RECOMMEND_LENGTH:
        return "fine"

status, message = length_checker(20)
status, message = length_checker(5)
status, message = length_checker(100)

# Reject length shorter than MIN_LENGTH and greater than MAX_LENGTH
# Give a warning for lengths shorter than recommended but accepts it
# Re-ask for the password length, if input is a non number or rejected
while True:
    # try:
    #     length = int(input("What is the password length? "))
    # except ValueError:
    #     print("Please enter a number!\n")
    #     #for readability in the console
    #     time.sleep(1)
    #     continue

    if status in ("too_short", "too_long"):
        print(message)
        continue

    if status in ("warning", "fine"):
        print(message)
    break



#Determine which characters are to be included in the password
while True:
    characters = ""
    letters = choosing_characters("letters")
    digits = choosing_characters("digits")
    symbols = choosing_characters("symbols")
    
    if yes_checker(letters):
        characters += string.ascii_letters

    if yes_checker(digits):
        characters += string.digits

    if yes_checker(symbols):
        characters += string.punctuation

    if len(characters) == 0:
        print("Please select at least one character type! ")
        continue
    break

# start an empty string
password = ""

# repeat until it reach to number
for _ in range(length):
    #pick a random character
    #add character to string
    password += secrets.choice(characters)

# print string
print(password)