import sys
import statistics

def get_target():
    if len(sys.argv) == 2: 
        try:
            target = float(sys.argv[1])
        except ValueError:
            sys.exit("Target must be a number.")
    else:
        sys.exit("Usage: python3 commute.py TARGET")
    return target

def get_rides():
    while True:
        try:
            rides = int(input("How many rides? "))
            if rides < 1:
                continue
            return rides
        except ValueError:
            pass

def log_rides(rides):
    costs = []
    for _ in range(rides):
        while True:
            try:
                cost = float(input("Cost: "))
                if cost > 0:
                    costs.append(cost)
                    break
            except ValueError:
                pass
    return costs

def summarize_fares(costs, target):
    if not costs:
        print("No rides logged.")
        return

    total = sum(costs)
    avg = statistics.mean(costs)

    print("\n--- COMMUTE SUMMARY ---")
    print(f"Rides: {len(costs)} | Total: {total:.2f}")
    print(f"Lowest: {min(costs):.2f} | Highest: {max(costs):.2f} | Average: {avg:.2f}")

    if total < target:
        print(f"Under target by {target - total:.2f}.")
    elif total == target:
        print("Right on target.")
    else:
        print(f"Over target by {total - target:.2f}.")

        
