messages = [
    {"role": "system", "content": "You are a concise SQL tutor."},
    {"role": "user", "content": "How do I filter rows?"},
]

# Add the assistant's reply and a follow-up user prompt
messages.append({"role": "assistant", "content": "Use the WHERE clause."})
messages.append({"role": "user", "content": "Show an example."})

print("Total turns:", len(messages))
print("Latest message:", messages[-1]["content"])