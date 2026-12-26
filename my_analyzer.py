import secrets
import string
import hashlib  
password = input("Enter your password: ")
print(len(password))
length = len(password)
score = 0
if length < 8:
    score = score + 10
elif length < 12:
    score = score + 30
else:
    score = score + 60
has_uppercase = any(char.isupper() for char in password)
if has_uppercase:
    score = score + 10
    print("Password contains uppercase letters.")
else:
    print("Password does not contain uppercase letters.")
has_lowercase = any(char.islower() for char in password)
if has_lowercase:
    score = score + 10
    print("Password contains lowercase letters.")
else:
    print("Password does not contain lowercase letters.")
has_digit = any(char.isdigit() for char in password)
if has_digit:
    score = score + 10
    print("Password contains digits.")
else:
    print("Password does not contain digits.")
has_special = any(not char.isalnum() for char in password)
if has_special:
    score = score + 10
    print("Password contains special characters.")
else:
    print("Password does not contain special characters.")
common_passwords = ["password", "123456", "qwerty", "abc123", "letmein", "admin", "welcome", "monkey", "login", "princess", "sunshine", "football", "iloveyou", "starwars", "dragon", "passw0rd", "master", "hello", "freedom", "whatever", "qazwsx", "trustno1", "654321", "jordan23", "harley", "1234"]
if password in common_passwords:
    print("Password is on the list of common passwords.")
for word in common_passwords:
    if word in password.lower():
        score = 20
        print("avoid using common words in your password:", word)
if len(password) >= 5 and len(set(password)) < 5:
    score = min(20, score)
    print("Too many repeated characters.")
print("Password strength score:", score)
if score >= 80:
    print("Password is strong.")
elif score >= 50:
    print("Password is moderate.")
else:
    print("Password is weak.")
if score < 80:
    for n in range(3):
        new_password = ''.join(secrets.choice(string.ascii_letters + string.digits + string.punctuation)
                               for i in range(12))
        print("Suggested strong password:", new_password)
salt = secrets.token_bytes(16)
hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600000)
print("Hash:", hashed.hex())