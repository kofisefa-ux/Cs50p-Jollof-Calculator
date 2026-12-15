def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))
    print("x cubed is", cube(x))


def square(n):
    return n * n


def cube(n):
    return n * n * n


def is_even(n):
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    return n % 2 == 0


if __name__ == "__main__":
    main()