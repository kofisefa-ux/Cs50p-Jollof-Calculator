import sys
if len(sys.argv) != 2:
    sys.exit()
try:
    limit = int(sys.argv[1])
    if limit <= 0:
        sys.exit("Number must be > 0.")
except ValueError:
    sys.exit("Enter a number.")

with open("names.txt", "w") as file:
    for _ in range(limit):
        name = input("What is your name? ").strip().capitalize()
        file.write(f"{name}\n")
