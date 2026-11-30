def main():
    bill = get_float("Enter Bill: ")
    people = get_people("Number of People: ")
    tip = get_tip("Enter tip percent: ")

    tip_amount = bill * (tip / 100)
    total_bill = bill + tip_amount
    per_person = total_bill / people

    print(f"\nTip amount: ${tip_amount:.2f}")
    print(f"Total bill: ${total_bill:.2f}")
    print(f"Each person pays: ${per_person:.2f}")

def get_float(prompt):
    while True:
        try:
            raw = input(prompt).strip().lstrip("$")
            x = float(raw)
            if x <= 0.0:
                raise ValueError
            return x
        except ValueError:
            pass 

def get_people(prompt):
    while True:
        try:
            people = int(input(prompt))
            if people <= 0:
                raise ValueError
            return people
        except ValueError:
            pass

def get_tip(prompt):
    while True:
        try:
            raw = input(prompt).strip().rstrip("%")
            tip = float(raw)
            if tip < 0:
                raise ValueError
            return tip
        except ValueError:
            pass

if __name__ == "__main__": 
    main()