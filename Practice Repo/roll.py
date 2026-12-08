import random
import string
import sys


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pass.py <length>")

    try:
        length = int(sys.argv[1])
        if length < 4:
            sys.exit("Length must be at least 4")
    except ValueError:
        sys.exit("Length must be an integer")

    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choices(characters, k=length))
    print(f"Generated Password: {password}")


if __name__ == "__main__":
    main()
