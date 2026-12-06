import sys
import random
import statistics

def get_max():
    if len(sys.argv) < 2:
        sys.exit("Enter an integer after file.py")
    elif len(sys.argv) > 2:
        sys.exit(1)
    else:
        try:
            limit = int(sys.argv[1])
        except ValueError:
            sys.exit(1)
    return limit

def get_rounds():
    while True:
        try:
            rounds = int(input("How many rounds? "))
            if rounds < 1:
                continue
            return rounds
        except ValueError:
            continue

def run_rounds(rounds, limit):
    rolls = []
    for round_num in range(1, rounds + 1):
        roll = random.randint(1, limit)
        rolls.append(roll)
        print(f"Round {round_num}: You rolled a {roll}")
    return rolls

def summarize(rolls):
    if not rolls:
        print("No rounds played.")
        return
    
    rounds_played = len(rolls)
    min_roll = min(rolls)
    max_roll = max(rolls)
    avg_roll = statistics.mean(rolls)
    mid_roll = statistics.median(rolls)
    recent_roll = statistics.multimode(rolls)

    print("\n--- LUCK SUMMARY ---")
    print(f"Rounds played: {rounds_played}")
    print(f"Lowest roll: {min_roll} | Highest roll: {max_roll}")
    print(f"Average roll: {avg_roll:.1f}")
    print(f"Median roll: {mid_roll:.1f}")
    print(f"Most common roll(s): {', '.join(str(roll) for roll in recent_roll)}")
