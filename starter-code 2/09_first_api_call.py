from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()  # Automatically reads OPENAI_API_KEY from environment

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Give me 3 startup names for an AI vet."}],
    temperature=0.7,
)

print(response.choices[0].message.content)