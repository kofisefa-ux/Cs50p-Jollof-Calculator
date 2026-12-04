import asyncio
from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()
client = AsyncOpenAI()

async def summarize(topic: str) -> str:
    res = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"1-sentence summary of {topic}"}],
    )
    return res.choices[0].message.content

async def main():
    topics = ["Vector DBs", "Tool Calling", "Prompt Caching", "RAG"]
    # Fires all 4 requests at once and returns results in the same order
    results = await asyncio.gather(*(summarize(t) for t in topics))
    for topic, summary in zip(topics, results):
        print(f"{topic}: {summary}")

asyncio.run(main())