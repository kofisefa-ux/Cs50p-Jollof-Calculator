import statistics
from rolls import get_sides, roll_dice

def main():
    sides = get_sides()
    rolls = roll_dice(sides)
    show_stats(rolls)

def show_stats(rolls_list):
    print(f"Rolled {len(rolls_list)} times: {rolls_list}")
    print(f"Mean: {statistics.mean(rolls_list)}")
    print(f"Median: {statistics.median(rolls_list)}")
    print(f"Mode: {statistics.mode(rolls_list)}")

if __name__ == "__main__":
    main()