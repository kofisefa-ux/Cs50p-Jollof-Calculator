import sys

c = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
f = (c * 9 / 5) + 32
print(f"{c:.1f}C = {f:.1f}F")