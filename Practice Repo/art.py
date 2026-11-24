def main():
    age = get_age()
    age_in_days = age * 365
    print(f"You are {age_in_days} years old.\n")


def get_age(age):
    while True:
        age = int(input("How old are you? "))
        if age > 0:
            break
        return age
    main()