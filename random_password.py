import random
import string

print("Password Generator")
print("------------------")


length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)
    print("Generated Password:", password)
