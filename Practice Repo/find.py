import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python find.py <4-digit code>")

code = sys.argv[1]

if len(code) != 4:
    sys.exit("Code must be 4 digits")
if not code.isdigit():
    sys.exit("Code must contain only numbers")

with open("code.txt") as file:
    for line in file:
        if code == line.rstrip():
            sys.exit("Succesfully logged in")

print("Incorrect password")