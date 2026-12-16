import sys

def main():
    money = get_money()
    people = get_people("How many people? ")
    print(f"{people} people sharing ${money}")
    if people is None:
        return
    per_person = share(money, people)
    print(f"Each person: {per_person}")

def get_people(prompt):
    while True:
        raw = input(prompt).strip().lower()
        if raw == "done":
            return None
        try:
            people = int(raw)
            if people <= 0:
                print("Enter at least 1 person or 'done'.")
                continue
            return people
        except ValueError:
            pass

def get_money():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 money.py AMOUNT")
    try:
        money = float(sys.argv[1])
        if money <= 0:
            sys.exit("AMOUNT must be > 0.")
        return money
    except ValueError:
        sys.exit("AMOUNT must be a number.")

def share(money, people):
    if people <= 0:
        raise ValueError("Number of people must be greater than 0.")
    try:
        per_person = round(money / people, 2)
        return per_person
    except ValueError as e:
        print(e)
        return None
        
    



if __name__ == "__main__":
    main()