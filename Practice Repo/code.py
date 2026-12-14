def main():
    x = get_int("Enter a number: ")


def get_int(prompt):
    while True:
        raw = input(prompt).strip().lower()
        if raw == "done":
            return None
        try:
            value = int(raw)
            return value
        except ValueError:
            pass


main()