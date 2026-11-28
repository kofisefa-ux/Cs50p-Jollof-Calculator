def main():
    workouts = get_values()
    print_summary(workouts)
 
# Crash proofing the code.
def get_calories(prompt):
    while True:
        raw = input(prompt).strip().lower()
        if raw == "cancel":
            print("Cancelled.")
            return None
        try:
            value = int(raw)
            if value <= 0:
                print("Enter a number greater than 0.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a whole number or 'cancel'.")

# Get exercises and calories burnt and put them in workouts.
def get_values():
    workouts = {}
    while True:
        exercise = input("Enter exercise name (or 'done' to finish): ").strip().lower()
        if exercise == "done":
            break
        calories = get_calories(f"Calories burned for {exercise}: ")
        if calories is None:
            continue
        workouts[exercise] = calories
    return workouts

# Print a summary of execerises and calories burnt.
def print_summary(workouts):
    print("\n--- WORKOUT SUMMARY ---")
    for exercise, calories in workouts.items():
        print(f"- {exercise.capitalize()}: {calories} cal")

    total_calories = sum(workouts.values())
    print(f"Exercises logged: {len(workouts)}")
    print(f"Total calories burned: {total_calories}")

    if total_calories < 200:
        print("Light session—nice warm-up or quick movement!")
    elif total_calories < 500:
        print("Solid workout! Good consistency.")
    else:
        print("Heavy session! Don't forget to hydrate and recover.")

#call main()
main()