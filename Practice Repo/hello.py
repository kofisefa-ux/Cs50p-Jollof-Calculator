def main():
    x, y = get_fraction()
    percent = convert(x, y)
    if percent <= 1:
        print("E")
    elif percent >= 99:
        print("F")
    else:
        print(f"{percent}%")
    

def get_fraction():
    while True:
        try:
            fraction = input("Fraction: ")
            x_str, y_str = fraction.split("/")
            x = int(x_str)
            y = int(y_str)

            if x < 0 or y < 0 or x > y:
                raise ValueError
            if y == 0:
                raise ZeroDivisionError

            return x, y
        except (ValueError, ZeroDivisionError):
            pass

def convert(x, y):
    percent = round((x / y) * 100)
    return percent

main()