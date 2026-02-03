# Password Strength Checker
# A tool that analyzes a password and tells the user how strong or weak it is

import hashlib
import re
import getpass

def check_password_strength(password):
    score = 0
    issues = []

    if len(password) >= 8:
        score += 1
    else:
        issues.append("Password should be at least 8 characters long")

    if re.search("[a-z]", password):
        score += 1
    else:
        issues.append("Add at least one lowercase letter")

    if re.search("[A-Z]", password):
        score += 1
    else:
        issues.append("Add at least one uppercase letter")

    if re.search("[0-9]", password):
        score += 1
    else:
        issues.append("Add at least one number")

    if re.search("[!@#$%^&*()_+=-]", password):
        score += 1
    else:
        issues.append("Add at least one special character")

    return score, issues
def hash_password(password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    return hashed

def save_to_file(hashed_password):
    with open("password.txdt", "a") as file:
        file.write(hashed_password + "\n")



password = getpass.getpass("Enter your password: ")
strength, problems = check_password_strength(password)

print(f"\nPassword Score: {strength}/5")

if strength <= 2:
    print("Weak Password ")
elif strength == 3:
    print("Medium Password ")
else:
    print("Strong Password ")

if problems:
    print("\nSuggestions:")
    for p in problems:
        print("- " + p)

hashed = hash_password(password)
print("\nHashed Password (SHA-256):")
print(hashed)

save_to_file(hashed)
print("Hash saved to passwords.txt")