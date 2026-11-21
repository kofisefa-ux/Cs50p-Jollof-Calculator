def shop(prices):
    cart = []
    total = 0.0

    while True:
        item = input("Enter an item (or type 'checkout' to finish): ").lower().strip()

        if item == "checkout":
            break

        if item in prices:
            cart.append(item)
            total += prices[item]
            print(f"Added {item} (${prices[item]:.2f})")
        else:
            print("Sorry, that item isn't available.")

    return cart, total


def print_receipt(cart, prices, total):
    print("\n--- RECEIPT ---")
    for bought_item in cart:
        print(f"- {bought_item}: ${prices[bought_item]:.2f}")

    print(f"Items bought: {len(cart)}")
    print(f"Total: ${total:.2f}")


def main():
    items = {
        "apple": 1.50,
        "banana": 0.75,
        "bread": 2.50,
        "milk": 3.25,
        "eggs": 4.00,
        "cheese": 5.50,
        "coffee": 8.00,
        "rice": 3.75,
        "chicken": 7.50,
        "pasta": 1.80,
    }

    cart, total = shop(items)
    print_receipt(cart, items, total)


if __name__ == "__main__":
    main()