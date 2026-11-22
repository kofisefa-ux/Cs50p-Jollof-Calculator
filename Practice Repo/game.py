def main():
    counts = get_word()
    print_summary(counts)


def get_word():
    counts = {}

    while True:
        x = input("Word: ").strip()
        if x.isalpha():
            x = x.lower()
        else:
            print("Enter a real word!")
            continue
        if x == "stop":
            break

        if x in counts:
            counts[x] += 1
        else:
            counts[x] = 1

    return counts


def print_summary(counts):
    print("\n--- WORD COUNTS ---")
    for word, count in counts.items():
        if count > 1:
            print(f"{word}: {count}x")
        else:
            print(f"{word}: {count}")

    print(f"Unique words: {len(counts)}")


main()