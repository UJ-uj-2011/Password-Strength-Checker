from password_checks import check_uppercase

name = input("Enter your name: ")
password = input("Enter the password: ")

#checks the length
password_length = len(password)
score = 0

# Check uppercase letters
has_upper = False
for x in password:
    if x.isupper():
        has_upper = True

# Check lowercase letters
has_lower = False
for x in password:
    if x.islower():
        has_lower = True

# Check numbers
has_digit = False
for x in password:
    if x.isdigit():
        has_digit = True

# Check special characters
has_num = False
for x in password:
    if not x.isalnum() and not x.isdigit():
        has_num = True

# Calculate score
if password_length >= 8:
    score += 1
else:
    print("Password is too short")

if has_upper:
    score += 1
else:
    print("Password needs upper case.")

if has_lower:
    score += 1
else:
    print("Password needs lower case.")

if has_digit:
    score += 1
else:
    print("Password needs numbers.")

if has_num:
    score += 1
else:
    print("Password needs special characters.")

# Display result
print("Password strength score:", score, "/5")

if score <= 2:
    strength = "Weak"
    print("Password strength: Weak")
elif score <= 4:
    strength = "Medium"
    print("Password strength: Medium")
else:
    strength = "Strong"
    print("Password strength: Strong")

#Saves the scores
with open("scores.txt", "a") as file:
    file.write(f"{name}: {score}/5 - {strength}\n")