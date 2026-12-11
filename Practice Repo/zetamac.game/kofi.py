import sys
import random


def parse_max():
    if len(sys.argv) == 1:
        return 12
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 zetamac.py [MAX_NUM]")

    try:
        max_num = int(sys.argv[1])
    except ValueError:
        sys.exit("MAX_NUM must be an integer")

    if max_num < 2:
        sys.exit("Maximum number must be at least 2")
    return max_num


def run_session(max_num):
    got_right = 0
    got_wrong = 0

    while True:
        num1 = random.randint(1, max_num)
        num2 = random.randint(1, max_num)
        answer = num1 * num2
        raw = input(f"{num1} * {num2}:  ").lower().strip()
        if raw == "quit":
            break
        try:
            guess = int(raw)
        except ValueError:
            continue
        if guess == answer:
            got_right += 1
            continue
        else:
            got_wrong += 1
            continue
    return got_right, got_wrong

def print_results(got_right, got_wrong):
    total= got_right + got_wrong
    accuracy = (got_right / total) * 100 if total > 0 else 0
    print("=== Results ===")
    if total == 0:
        print("No questions answered.")
    print(f"Questions = {total}")
    print(f"You got {got_right} right and {got_wrong} wrong.")
    print(f"Accuracy = {accuracy:.0f}%")
    
