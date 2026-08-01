import random

lowercase = "abcdefghijklmnopqrstuvwxyz"
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"

all_characters = lowercase + uppercase + numbers

length = int(input("Enter password length: "))

password = []

for i in range(length):
    character = random.choice(all_characters)
    password.append(character)

random.shuffle(password)

final_password = "".join(password)
print("Generated Password:", final_password)