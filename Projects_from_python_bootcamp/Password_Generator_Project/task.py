# import random
#
# letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
# numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
# symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
#
# print("Welcome to the PyPassword Generator!")
# nr_letters = int(input("How many letters would you like in your password?\n"))
# if nr_letters <1 or nr_letters > 10:
#     for _ in range(1,10):
#         nr_letters = random.randint(1, 10)
#
# nr_symbols = int(input(f"How many symbols would you like?\n"))
# if nr_symbols < 1 or nr_symbols > 9:
#     for _ in range(1,9):
#         nr_symbols = random.randint(1, 9)
# nr_numbers = int(input(f"How many numbers would you like?\n"))
# if nr_numbers < 1 or nr_numbers > 9:
#     for _ in range(1,9):
#         nr_numbers = random.randint(1, 9)
# print(f"Generating a password with {nr_letters} letters, {nr_symbols} symbols, and {nr_numbers} numbers.")
# password = random.choices(letters, k=nr_letters) + \
#            random.choices(symbols, k=nr_symbols) + \
#            random.choices(numbers, k=nr_numbers)
# random.shuffle(password)
# password = ''.join(password)
# print(f"Your password is: {password}")

import random

letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers = '0123456789'
symbols = '!#$%&()*+'

print("Welcome to the PyPassword Generator!")

# Input number of characters
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))

# Generate the password
password = random.choices(letters, k=nr_letters) + \
           random.choices(symbols, k=nr_symbols) + \
           random.choices(numbers, k=nr_numbers)

# Shuffle and print the password
random.shuffle(password)
print(f"Your password is: {''.join(password)}")
