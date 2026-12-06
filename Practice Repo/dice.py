import roll

def main():
    limit = roll.get_max()
    rounds = roll.get_rounds()
    rolls = roll.run_rounds(rounds, limit)
    roll.summarize(rolls)

if __name__ == "__main__":
    main()
