import sys

def get_int():
    if sys.argv != 2:
        sys.exit()
    try:
        max = sys.argv[1]
    except ValueError:
        sys.exit("Enter an Integer.")
    