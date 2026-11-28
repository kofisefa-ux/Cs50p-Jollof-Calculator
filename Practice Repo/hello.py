def main():
    fare = get_bill()
    people = get_share()
    shares = fare / people
    print(f"Everyone pays ${shares:.2f}")      

def get_bill():
    while True:
        try:
            x = float(input("Enter a bill: "))
            if x <= 0:
                raise ValueError("Number must be positive")
        except ValueError:
            pass
        else:
            return x

def get_share():
    while True:
        try:
            n = int(input("Enter people: "))
            if n <= 0:
                raise ValueError("Number must be positive")
        except ValueError:
            pass 
        else:
            return n
main()