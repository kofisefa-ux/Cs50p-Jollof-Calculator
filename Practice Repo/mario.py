def main():
    menu = {
       "samosa" : 4.00,
       "hotdog" : 5.00,
       "coke" : 7.00,
        "croissant" : 10.00
    }
    order = []
    total = 0.0

    while True:
        item = input("Item: ").strip().lower()
        if item == "done":
            break
        elif item in menu:
            order.append(item)
            total += menu[item]
        else:
            print("Sorry, that's not on the menu.")

    if order:
        print(f"Ordered: {', '.join(order)}")
    else:
        print("Ordered: nothing")
    print(f"Total: ${total:.2f}")


main()