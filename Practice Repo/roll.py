import sys

def get_mins():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 focus.py <goal_minutes>")
    try:
        goal = float(sys.argv[1])
    except ValueError:
        sys.exit("Goal must be a number.")
    if goal <= 0:
        sys.exit("Enter a number higher than 0.")
    return goal
    
