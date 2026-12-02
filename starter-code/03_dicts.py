# Every LLM chat message is a dictionary with "role" and "content"
message = {
    "role": "user",
    "content": "Summarize this contract in 3 bullets.",
    "temperature": 0.2,
}

# Safe access: .get() returns a default instead of crashing with KeyError
model = message.get("model", "gpt-4o-mini")
print(message["content"])