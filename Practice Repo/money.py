import sys

def main():
    value = get_int()
    print(f"Your number was {value}.")

def get_int():
    if len(sys.argv) != 2:
        sys.exit()
    try:
        value = int(sys.argv[1])
        if value <= 0:
            sys.exit("Number must be more than 0.")
        return value
    except ValueError:
        sys.exit("Enter a valid integer.")
