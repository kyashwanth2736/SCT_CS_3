## Task 3 – Password Strength Checker

### Objective
Implement a tool to assess password strength based on common security criteria.

### Tools Used
- Python 3
- `re` module (Regular Expressions)

### Description
This program evaluates passwords based on:
- Minimum length of 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character (`!@#$%^&*(),.?":{}|<>`)

A score is calculated based on how many criteria are met, and the password is classified as:
- Very Weak
- Weak
- Moderate
- Strong
- Very Strong

### How to Run
1. Run the program:  
   ```bash
   python password_strength.py
### Output
Enter a password to check: Yashu@1271

Password Strength: Very Strong



Enter a password to check: yashu@1271

Password Strength: Strong



Enter a password to check: yashu1271

Password Strength: Moderate



Enter a password to check: Yashu1271

Password Strength: Strong



Enter a password to check: Yashu

Password Strength: Weak



Enter a password to check: yashu

Password Strength: Very Weak
