COINS = {
    "penny": 0.01,
    "nickel": 0.05,
    "dime": 0.10,
    "quarter": 0.25,
}


def main():
    jar = collect_coins(COINS)
    print_summary(jar, COINS)


def get_count(prompt):
    while True:
        try:
            count = int(input(prompt))
            if count >= 0:
                return count
        except ValueError:
            pass

def collect_coins(coins):
    jar = {}
    jar[coin] = 0
    while True:
        coin = input("Enter coin: ").strip().lower()
        if coin == "done":
            return jar
        elif coin in coins:
            count = get_count(f"How many {coins}s? ")
            jar[coin] += count
        else:
            print("Unrecognized coin, try 'dime' or 'penny")
            continue
    
        


if __name__ == "__main__":
    main()