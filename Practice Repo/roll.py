import random
import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python3 streak.py <count>")

n = int(sys.argv[1])
picks = [random.randint(1, 10) for _ in range(n)]
print(f"Picked {len(picks)} numbers | Avg: {sum(picks) / len(picks):.1f}")