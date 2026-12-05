# Create a .env file in this same folder first with:
# OPENAI_API_KEY=sk-proj-your-actual-key-here

import os
from dotenv import load_dotenv

load_dotenv()  # Reads .env into environment variables

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("Missing OPENAI_API_KEY in .env file!")

print("API key loaded successfully!")