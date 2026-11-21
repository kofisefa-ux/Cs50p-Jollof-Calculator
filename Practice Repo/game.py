def main():
    minutes_by_subject = {}

    while True:
        subject = input("Subject: ").strip()
        if subject.lower() == "stop":
            break
        elif subject.lower() == "":
            print("Enter a real subject!")
            continue

        minutes = int(input("Minutes: "))
        if subject in minutes_by_subject:
            minutes_by_subject[subject] += minutes
        else:
            minutes_by_subject[subject] = minutes

    print("\nStudy Summary:")
    total = 0
    for subject in minutes_by_subject:
        print(f"- {subject}: {minutes_by_subject[subject]} mins")
        total += minutes_by_subject[subject]

    print(f"Total: {total} mins")


main()