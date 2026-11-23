def main():
    prices = []

    while True:
        item = input("Enter an item (or 'done'): ").strip().lower()
        if item == "done":
            break

        price = float(input("enter a price: "))
        if price < 0:
            print("Price cannot be negative.")
            break
        prices.append(price)

    total = 0
    for price in prices:
        total += price

    print(f"Items: {len(prices)} | Total: ${total:.2f}")


main()