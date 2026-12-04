import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

def get_order_status(order_id: str) -> str:
    return json.dumps({"order_id": order_id, "status": "Shipped", "eta": "2 days"})

tools = [{"type": "function", "function": {
    "name": "get_order_status",
    "description": "Look up shipping status by order ID.",
    "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]},
}}]
messages = [{"role": "system", "content": "You are a helpful support assistant."}]

while (user_input := input("You: ")) != "quit":
    messages.append({"role": "user", "content": user_input})
    msg = client.chat.completions.create(model="gpt-4o-mini", messages=messages, tools=tools).choices[0].message
    messages.append(msg)
    if msg.tool_calls:
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)
            result = get_order_status(**args)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
        reply = client.chat.completions.create(model="gpt-4o-mini", messages=messages).choices[0].message.content
    else:
        reply = msg.content
    print(f"AI: {reply}")