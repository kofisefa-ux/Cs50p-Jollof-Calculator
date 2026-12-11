from roll import get_mins, log_sessions, check_goal
import statistics

def main():
    goal = get_mins()
    sessions = log_sessions()
    
    if not sessions:
        print("No sessions logged.")
        return
    total = sum(sessions)
    avg = statistics.mean(sessions)
    print(f"\nSessions: {len(sessions)} | Total: {total}mins | Avg: {avg:.1f}mins")
    check_goal(goal=goal, sessions=sessions)

if __name__ == "__main__":
    main()
