def main():
    menu = {
        "espresso": 3.00,
        "latte": 4.50,
        "cappuccino": 4.25,
        "mocha": 5.00,
    }
    orders = take_order(menu)
    print_order(orders, menu)

def take_order(menu):
    orders = []
    while True:
        drink = input("Enter drink name (or 'done' to finish): ").strip().lower()
        if drink == "done":
            return orders
        if drink in menu:
            orders.append(drink)
            print(f"Added {drink} (${menu[drink]:.2f})")
        else:
            print("That drink isn't on the menu.")

def print_order(orders, menu):
    print("\n===RECEIPT===")
    total = 0.0
    for drink in orders:
        price = menu[drink]
        total += price
        print(f"- {drink.title()}: ${price:.2f}")
    print(f"Items ordered: {len(orders)}")
    print(f"Total: ${total:.2f}")


main()