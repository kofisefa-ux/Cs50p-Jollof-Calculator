def main():
    while True:
        money = get_money()
        interest = get_interest()
        time = float(input("How long are you investing? "))
        total = calculate_total(money, interest, time)
        print(f"Total after {time} years = ${total:.2f}")
        ask_end()

def get_money():
    while True:
        try:
            n = float(input("How much are you investing? "))
            if n > 0:
                return n
        except ValueError:
            pass

def get_interest():
    while True:
        raw = input("What is your interest in %? ").strip().rstrip("%")
        try:
            return float(raw)
        except ValueError:
            pass

def ask_end():
    while True:
                end = input("Would you like to reinvest?(y/n): ").strip().lower()
                if end in ("yes", "y"):
                    break
                if end in ("no", "n"):
                    return



def calculate_total(money, interest, time):
    earned_interest = money * (interest / 100) * time
    return money + earned_interest

main()
