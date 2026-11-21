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

cart = []
total = 0.0 
def shop():
    while True:
        item = input("Enter an item(or type 'checkout' to finish): ").lower().strip()

        if item == "checkout":
            break
        