import random

def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level < 1:
                raise ValueError
            return level
        except ValueError:
            pass

def get_guess():
    while True:
        try:
            guess = int(input("Guess: "))
            if guess < 1:
                raise ValueError
            return guess
        except ValueError:
            pass
def check(guess, number):
    if guess < number:
        print("Too small!")
    elif guess > number:
        print("Too large!")
    else:
        print("Just right!")