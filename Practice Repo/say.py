import random
import sayings


# Use functions from imported files and libs.
def main():
    level = sayings.get_level()
    number = random.randint(1, level)
    while True:
        guess = sayings.get_guess()
        sayings.check(guess, number)
        if guess == number:
            break

if __name__ == "__main__":
    main()