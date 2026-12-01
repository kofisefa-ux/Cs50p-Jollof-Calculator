def main():
    distance = get_float("Trip distance: ")
    efficiency = get_float("Fuel efficiency (per unit): ")
    price_per_unit = get_float("Fuel price per unit: ")

    fuel_needed = distance / efficiency
    total_cost = fuel_needed * price_per_unit

    print(f"\nFuel needed: {fuel_needed:.2f} units")
    print(f"Total cost: ${total_cost:.2f}")


def get_float(prompt):
    while True:
        try:
            raw = input(prompt).strip().lstrip("$").rstrip("km").rstrip("units")
            value = float(raw)
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            pass

if __name__ == "__main__":
    main()
    