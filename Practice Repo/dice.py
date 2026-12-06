import roll

def main():
    target = roll.get_target()
    rides = roll.get_rides()
    costs = roll.log_rides(rides)
    roll.summarize_fares(costs, target)

if __name__ == "__main__":
    main()