import random
import string

def generate_password(length):
    chars = string.ascii_uppercase + string.ascii_lowercase + string.digits + "!@#$%&*?_"
    password = "".join(random.choice(chars) for _ in range(length))
    return password

def check_password_strength(password):
    has_len = len(password) >= 8
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%&*?_" for c in password)

    passed_rules = sum([has_len, has_lower, has_upper, has_digit, has_special])
    failed_rules = 5 - passed_rules

    if failed_rules >= 3:
        strength = "Weak"
    elif failed_rules == 2:
        strength = "Medium"
    elif failed_rules == 1:
        strength = "Strong"
    else:
        strength = "Very strong"

    suggestions = []
    if not has_len:
        suggestions.append("- Increase the length to at least 8 characters")
    if not has_upper:
        suggestions.append("- Add uppercase letters")
    if not has_lower:
        suggestions.append("- Add lowercase letters")
    if not has_digit:
        suggestions.append("- Add numbers")
    if not has_special:
        suggestions.append("- Add special characters")

    return strength, suggestions

print("1: Random Password Generator")
print("2: Password Strength Checker")
choice = input("Select an option (1/2): ")

if choice == "1":
    length = int(input("Enter password length (min 8): "))
    if length < 8:
        length = 8
    
    while True:
        pwd = generate_password(length)
        print(f"Generated Password: {pwd}")
        more = input("Generate another one? (y/n): ").lower()
        if more != 'y':
            break

elif choice == "2":
    while True:
        pwd = input("Enter your password: ")
        strength, suggestions = check_password_strength(pwd)
        print(f"Password Strength: {strength}")
        
        if suggestions:
            print("Suggestions to improve your password:")
            for s in suggestions:
                print(s)
        
        retry = input("Do you want to test another password? (y/n): ").lower()
        if retry != 'y':
            break