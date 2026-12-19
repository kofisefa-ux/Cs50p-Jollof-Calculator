import sys

if len(sys.argv) != 2:
    sys.exit()
try:
    limit = int(sys.argv[1])
    if limit <= 0:
     sys.exit("number must be more than 0.")
except ValueError:
    sys.exit("Enter a number.")

file = open("names.txt", "w")

for _ in range(limit):
   name = input("What is your name? ")
   file.write(f"{name}\n")

file.close()

