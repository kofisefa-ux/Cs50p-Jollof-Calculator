import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python age.py <age>")
try:
    age = int(sys.argv[1])
    if age <= 0:
        sys.exit("Age must be a positive number.")
except ValueError:
    sys.exit("Age must be a whole number.")

print(f"You are {age} years old.")