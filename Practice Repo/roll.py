import sys

def get_mins():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 focus.py <goal_minutes>")
    try:
        goal = int(sys.argv[1])
    except ValueError:
        sys.exit("Goal must be a number.")
    if goal <= 0:
        sys.exit("Enter a number higher than 0.")
    return goal

def log_sessions():
    sessions = []
    session_count = 1
    while True:
        raw = input(f"Input minutes for focus[{session_count}]: ").strip().lower()
        if raw == "done":
            return sessions
        try:
            mins = int(raw)
            if mins > 0:
                sessions.append(mins)
        except ValueError:
            pass
        session_count += 1

def check_goal(sessions, goal):
    total = sum(sessions)
    if total > goal:
        print(f"Passed your goal by {total - goal} mins!")
    elif total == goal:
        print("Hit your goal right on the dot!")
    else:
        print(f"Missed your goal by {goal - total} mins.")