PROMOS = {
    "SAVE10": ("percent", 0.10),
    "SAVE20": ("percent", 0.20),
    "FLAT5": ("flat", 5.0),
    "FLAT10": ("flat", 10.0),
    "WELCOME15": ("percent", 0.15),
}


def calculate_delivery_fee(subtotal, distance_km):
    if subtotal < 0 or distance_km < 0:
        raise ValueError
    if subtotal >= 50.0:
        return 0.0
    base = 2.50
    per_km = 1.25
    return round(base + (per_km * distance_km), 2)


def apply_promo(total, code):
    if total < 0:
        raise ValueError
    clean_code = code.strip().upper()
    if clean_code not in PROMOS:
        raise ValueError
    discount_type, amount = PROMOS[clean_code]
    if discount_type == "percent":
        discounted = total - (total * amount)
    else:
        discounted = total - amount
    return round(max(0.0,discounted), 2)
    
def get_float(prompt):
    while True:
        try:
            raw = input(prompt).strip().lower()
            if raw == "done":
                return None
            value = float(raw)
            return value
        except ValueError:
            print("Please enter a valid number.")

        