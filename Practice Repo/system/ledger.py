def main():
    total = float(input("Enter Total: "))
    people = int(input("How many people: "))


def split(total, people):
    if people <= 0:
        raise ValueError("Need at least 1 person")
    if total < 0:
        raise ValueError("Total cannot be negative")

    return round(total / people, 2)

if __name__ == "__main__":
    main()