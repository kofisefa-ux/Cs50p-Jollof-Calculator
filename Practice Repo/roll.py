words = ["git", "commit", "python", "streak", "code"]
lengths = {w: len(w) for w in words}
longest = max(lengths, key=lengths.get)
print(f"Longest word: {longest} ({lengths[longest]} letters)")