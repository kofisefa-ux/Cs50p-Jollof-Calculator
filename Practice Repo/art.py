cards = {
    "int": "integer",
    "float": "decimal",
    "str": "string",
    "bool": "boolean",
}

correct = []
missed = []

for term, answer in cards.items():
    guess = input(f"What is  a '{term}'? ").strip().lower()
    if guess == answer:
        print("Correct!")
        correct.append(term)
    else:
        print(f"Missed! Answer: {answer}")
        missed.append(term)

print(f"\nScore: {len(correct)}/{len(cards)}")