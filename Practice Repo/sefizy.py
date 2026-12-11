import random
import sys


def get_int():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 random.py <max_int>")
    try:
        limit = int(sys.argv[1])
        if limit <= 0:
            sys.exit("Enter an integer > 0")
    except ValueError:
        sys.exit("Enter an Integer.")
    return limit


def randomize(limit):
    return random.randint(1, limit)

def main():
    limit = get_int()
    pick = randomize(limit)
    print(pick)

if __name__ == "__main__":
    main()