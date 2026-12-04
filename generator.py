import string
import secrets
import time

MIN_LENGTH = 8
RECOMMEND_LENGTH = 15
MAX_LENGTH = 64

#Filter out all other words
yes_no=("y", "yes", "n", "no")

#Function to ask the user if they want to include a certain character type in the password
def choosing_characters(char_type):
    while True:
            try:
                answer = str(input("Include " + char_type + "? (y/n) ")).lower().strip()
            except ValueError:
                print("Please enter yes or no! ")
                continue
            if answer not in yes_no:
                print("Please enter yes or no! ")
                continue
            break
    return answer

def yes_checker(response): 
    return response.startswith('y')

# def generator_password(letters: string, digits: string, symbols:string):


#Ask the user for the input until they enter a whole
# number greater than 0
while True:
    try:
        length = int(input("What is the password length? "))
    except ValueError:
        print("Please enter a number!")
        #for readability in the console
        time.sleep(1)
        continue
    if length < 0:
        print("Please enter a number greater than 0.")
        time.sleep(1)
        continue
    if length < MIN_LENGTH:
        print(f"For safety reason, it will not accept a password shorter than a {MIN_LENGTH}.\n"
              f"Password must be at least {MIN_LENGTH} characters long.\n")
        continue
    if length > MIN_LENGTH and length < RECOMMEND_LENGTH - 1:
        print(f"WARNING: {length} is allowed, but {RECOMMEND_LENGTH} or more characters is recommend for stronger password. "
              f"Only use {length} if the site allows it")
        break
    if length > MAX_LENGTH:
        print(f"WARNING: {length} is to long, recommend {MAX_LENGTH} or less")
        continue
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