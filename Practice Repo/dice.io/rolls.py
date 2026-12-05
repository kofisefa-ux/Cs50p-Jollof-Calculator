import statistics
import sys
import random

def get_sides():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 dice.py SIDES")
    try:
        sides = int(sys.argv[1])
    except ValueError:
        sys.exit
    if sides < 2:
        sys.exit
    return sides

def roll_dice(sides):
    rolls = []
    while True:
        try:
            count = int(input("How many times do you want to roll? "))
            if count < 1:
                print("Enter at least 1 roll.")
                continue
            break
        except ValueError:
            print("Please enter a whole number.")

    for _ in range(count):
        rolls.append(random.randint(1, sides))

    return rolls
