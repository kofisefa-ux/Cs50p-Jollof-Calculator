Python for AI Agents - Starter Code
Requires Python 3.9 or newer.

SETUP (run inside this folder)
1. Create a virtual environment: python -m venv .venv
2. Activate it: source .venv/bin/activate (Windows: .venv\Scripts\activate)
3. Install packages: pip install openai pydantic python-dotenv httpx
4. Create a .env file with: OPENAI_API_KEY=your-key-here
   Never share this file or upload it to GitHub.

RUN A SCRIPT
python 01_verify.py
(On Mac/Linux, use python3 if "python" is not found.)

SCRIPTS
01_verify.py           Check your environment
02_load_env.py         Load your API key (needs .env)
03_dicts.py            Message dictionaries
04_chat_history.py     Chat history lists
05_nested_json.py      Nested JSON
06_type_hints.py       Functions and type hints
07_pydantic_models.py  Pydantic models
08_tool_schemas.py     Tool schemas and validation
09_first_api_call.py   First LLM call *
10_retry_backoff.py    Retries and errors *
11_token_cost.py       Token usage and cost *
12_async_call.py       Async call *
13_async_gather.py     Concurrent calls *
14_cli_agent.py        CLI agent (type quit to exit) *
15_tool_registry.py    Tool registry pattern

* Needs an OpenAI API key. API usage is billed by OpenAI.
Prices in 11_token_cost.py can change; check OpenAI's pricing page.
