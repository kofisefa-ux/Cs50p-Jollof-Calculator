import sys

def get_int():
    if len(sys.argv) != 2:
        sys.exit("Usage: python code.py <number>")
    try:
        value = int(sys.argv[1])
        if value <= 0:
            sys.exit("Number must be greater than 0.")
        return value 
    except ValueError:
        sys.exit("Enter a valid int > 0.")

def main():
    x = get_int()
    print(f"{x} is > 0.")

if __name__ == "__main__":
    main()