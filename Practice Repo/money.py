import sys
if len(sys.argv) != 2:
    sys.exit()
if sys.argv[1].isalpha():
    name = sys.argv[1]
else:
    sys.exit("Enter your name.")

print("hello", name)