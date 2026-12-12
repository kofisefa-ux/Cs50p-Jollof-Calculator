from pricing import calculate_delivery_fee, apply_promo, get_float

def main():
    subtotal = get_float("Enter a subtotal: ")
    distance = get_float("Enter a distance in km: ")

    fee = calculate_delivery_fee(subtotal, distance)
    code = input("Enter a promo code(or press Enter to skip: )").strip().upper()
    total = subtotal + fee
    if code:
        try:
            total = apply_promo(total, code)
        except ValueError:
            print("Invalid promo code. Skipping discount.")
    
    if subtotal is None or distance is None:
        return

    fee = calculate_delivery_fee(subtotal, distance)
    code = input("Enter a promo code (or press Enter to skip): ").strip()
    total = subtotal + fee

    if code:
        try:
            total = apply_promo(total, code)
        except ValueError:
            print("Invalid promo code. Skipping discount.")

    print(f"Delivery fee: ${fee:.2f}")
    print(f"Total: ${total:.2f}")




if __name__ == "__main__":
    main()