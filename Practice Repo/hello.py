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
    while True:
        coin = input("Enter coin: ").strip().lower()
        if coin == "done":
            return jar
        elif coin in coins:
            count = get_count(f"How many {coin}s? ")
            jar[coin] = jar.get(coin, 0) + count
        else:
            print("Unrecognized coin, try 'dime' or 'penny")
            continue
    
def print_summary(jar, coins):
    total_coins = 0
    total_value =0.0
    for coin, count in jar.items():
        subtotal = count * coins[coin]
        total_coins += count
        total_value += subtotal
    print("=== SUMMARY ===")
    print(f"Grand Total: ${total_value:.2f}")
    print(f"Total coin count: {total_coins}")

if __name__ == "__main__":
    main()