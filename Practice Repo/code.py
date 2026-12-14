from random import randint
import sys

def main():
    number = get_int()
    choice = randint(1, number)
    print(choice)
    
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

if __name__ == "__main__":
    main()