import random 
import string

letter_lower=list(string.ascii_lowercase)
letter_upper=list(string.ascii_uppercase)
number=list(string.digits)
symbols=list(string.punctuation)

def check_password(password):

    has_lower=False
    has_upper=False
    has_number=False
    has_symbols=False

    for char in password:
        if char in letter_lower:
            has_lower = True
        elif char in letter_upper:
            has_upper = True
        elif char in number:
            has_number = True
        elif char in symbols:
            has_symbols = True

    score=0
    if len(password) >= 8:
        score += 1 

    if has_upper == True:
        score +=1

    if has_lower == True:
        score +=1

    if has_number == True:
        score +=1

    if has_symbols == True:
        score +=1

    if score == 5:
        print("It's very strong")
    elif score >= 3:
        print("It's medium")
    else:
        print("It's weak")

def generate_password(length):
    password_chars=[]

    password_chars.append(random.choice(letter_lower))
    password_chars.append(random.choice(letter_upper))
    password_chars.append(random.choice(number))
    password_chars.append(random.choice(symbols))

    all_chars = letter_lower + letter_upper + number + symbols  

    for _ in range(length-4):
        password_chars.append(random.choice(all_chars))

    random.shuffle(password_chars)
    return"".join(password_chars)

while True:
    print("\n--- Password Manager ---")
    print("1. Check Password Strength")
    print("2. Generate Strong Password")
    print("3. Exit")
    
    choice = input("Choose an option (1-3): ")

    if choice == "1":
        user_pass = input("Enter the password to check: ")
        check_password(user_pass)
        
    elif choice == "2":
        length = int(input("Enter desired password length (min 8): "))
        if length < 8:
            print("Password length must be at least 8 characters!")
        else:
            new_pass = generate_password(length)
            print(f"Your new password is: {new_pass}")
            
    elif choice == "3":
        print("Goodbye!")
        break
        
    else:
        print("Invalid choice, please try again.")