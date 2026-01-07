import re
def assess_password_strength(password):
    score = 0
    length_criteria = len(password) >= 8
    upper_criteria = bool(re.search(r'[A-Z]', password))
    lower_criteria = bool(re.search(r'[a-z]', password))
    number_criteria = bool(re.search(r'\d', password))
    special_criteria = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
    score += length_criteria
    score += upper_criteria
    score += lower_criteria
    score += number_criteria
    score += special_criteria
    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Moderate"
    elif score == 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength
password = input("Enter a password to check: ")
print("Password Strength:", assess_password_strength(password))
