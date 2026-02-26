import re

def check_password(password):

    strength = "Strong"
    suggestions = []

    # Length check
    if len(password) < 8:
        strength = "Weak"
        suggestions.append("Password should be at least 8 characters long")

    # Uppercase check
    if not re.search("[A-Z]", password):
        strength = "Weak"
        suggestions.append("Add at least one uppercase letter")

    # Lowercase check
    if not re.search("[a-z]", password):
        strength = "Weak"
        suggestions.append("Add at least one lowercase letter")

    # Number check
    if not re.search("[0-9]", password):
        strength = "Weak"
        suggestions.append("Add at least one number")

    # Special character check
    if not re.search("[@#$%^&*]", password):
        strength = "Weak"
        suggestions.append("Add at least one special character (@#$%^&*)")

    return strength, suggestions


password = input("Enter your password: ")

strength, suggestions = check_password(password)

print("\nPassword Strength:", strength)

if suggestions:
    print("\nSuggestions:")
    for s in suggestions:
        print("-", s)
else:
    print("\nYour password is secure!")