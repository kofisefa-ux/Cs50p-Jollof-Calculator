import sys
import requests


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python rate.py <BASE_CURRENCY> <TARGET_CURRENCY>")

    base = sys.argv[1].upper()
    target = sys.argv[2].upper()

    url = f"https://open.er-api.com/v6/latest/{base}"
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    rates = data.get("rates", {})
    if target not in rates:
        sys.exit(f"Could not find rate for {target}")

    rate = rates[target]
    print(f"1 {base} = {rate:.4f} {target}")


if __name__ == "__main__":
    main()

