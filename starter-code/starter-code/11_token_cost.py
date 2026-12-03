from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Explain RAG in one sentence."}],
)

usage = response.usage
input_cost = (usage.prompt_tokens / 1_000_000) * 0.15
output_cost = (usage.completion_tokens / 1_000_000) * 0.60

print(f"Tokens: {usage.prompt_tokens} in / {usage.completion_tokens} out")
print(f"Estimated cost: ${input_cost + output_cost:.6f}")