import sys

def check():
    if len(sys.argv) != 2:
        sys.exit()
    try:
        value = int(sys.argv[1])
        return value
    except ValueError:
        sys.exit("Enter a valid integer.")
    