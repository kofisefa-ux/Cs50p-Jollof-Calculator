from ledger import split


def main():
    total = get_float("Enter Total: ")
    if total is None:
        return

    people = get_int("How many people: ")
    if people is None:
        return

    share = split(total, people)
    print(f"Each person pays: {share:.2f}")


def get_float(prompt):
    while True:
        raw = input(prompt)
        if raw == "done":
            return None
        try:
            return float(raw)
        except ValueError:
            pass


def get_int(prompt):
    while True:
        raw = input(prompt)
        if raw == "done":
            return None
        try:
            return int(raw)
        except ValueError:
            print("Enter a whole number or 'done'.")


if __name__ == "__main__":
    main()