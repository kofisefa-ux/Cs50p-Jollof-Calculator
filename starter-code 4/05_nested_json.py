import json

raw_json = '{"choices": [{"message": {"role": "assistant", "content": "Done!"}}]}'
data = json.loads(raw_json)  # JSON string -> Python dict

# Step-by-step path: dict -> list index 0 -> dict -> dict
reply = data["choices"][0]["message"]["content"]

# Converting a Python dict back into a JSON string for an API payload
payload_str = json.dumps({"prompt": reply, "stream": False}, indent=2)
print(reply)