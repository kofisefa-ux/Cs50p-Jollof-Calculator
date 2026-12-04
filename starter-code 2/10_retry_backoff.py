import time
from dotenv import load_dotenv
from openai import OpenAI, RateLimitError, APIConnectionError, APIError

load_dotenv()
client = OpenAI(timeout=15.0)

for attempt in range(3):
    try:
        res = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "Hello!"}],
        )
        print(res.choices[0].message.content)
        break
    except RateLimitError:
        if attempt == 2:
            print("Still rate limited after 3 attempts. Check your usage and billing.")
            break
        time.sleep(2 ** attempt)  # Exponential backoff: 1s, then 2s
    except (APIConnectionError, APIError) as err:
        print(f"API failed: {err}")
        break
