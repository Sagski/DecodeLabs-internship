# -- RANDOM PASSWORD GENERATOR --

import random
import string

# string module gives us ready-made character sets so we don't type them manually
# string.ascii_letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
# string.digits        = '0123456789'
# string.punctuation   = '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'

print("=== Password Generator ===\n")

while True:
    try:
        length = int(input("Enter password length: "))
        if length < 4:
            print("Minimum length is 4. Try again.\n")
            continue
        break
    except ValueError:
        print("Please enter a valid number.\n")

print("\nInclude in password?")
use_letters = input("  Letters (a-z, A-Z)? (yes/no): ").lower() != 'no'
use_digits  = input("  Numbers (0-9)?      (yes/no): ").lower() != 'no'
use_symbols = input("  Symbols (!@#$...)?  (yes/no): ").lower() != 'no'

# Build the pool of characters to pick from based on user choices
pool = ''
if use_letters: pool += string.ascii_letters
if use_digits:  pool += string.digits
if use_symbols: pool += string.punctuation

if not pool:
    print("\nNo character types selected. Using letters and numbers by default.")
    pool = string.ascii_letters + string.digits

# Guarantee at least one character from each chosen type
# This prevents a password like '11111111' that uses only one type by luck
guaranteed = []
if use_letters: guaranteed.append(random.choice(string.ascii_letters))
if use_digits:  guaranteed.append(random.choice(string.digits))
if use_symbols: guaranteed.append(random.choice(string.punctuation))

# Fill the rest of the password with random picks from the full pool
remaining = [random.choice(pool) for _ in range(length - len(guaranteed))]

# Combine and shuffle so the guaranteed characters aren't always at the start
password_list = guaranteed + remaining
random.shuffle(password_list)

# join() stitches the list of characters into one string
password = ''.join(password_list)

print(f"\nGenerated password: {password}")
print(f"Length: {len(password)} characters")