import sys
import requests


def main():
    # 1. Check command-line argument using sys.argv (Week 4)
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Invalid amount")

    url = "https://api.coincap.io/v2/assets/bitcoin"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        # Extract the price from the nested JSON dictionary
        price = float(data["data"]["priceUsd"])
    except (requests.RequestException, ValueError, KeyError):
        sys.exit("Error fetching Bitcoin price")

    # 3. Calculate and format to 4 decimal places with commas (Week 0/1)
    total = n * price
    print(f"${total:,.4f}")


if __name__ == "__main__":
    main()