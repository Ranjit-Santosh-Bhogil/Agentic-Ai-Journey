# lesson1/raw_call.py
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.environ.get("BASE_URL", "https://aicredits.in/v1")
URL = f"{BASE_URL.rstrip('/')}/chat/completions"
HEADERS = {
    "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
    "content-type": "application/json",
}

def ask(messages: list[dict]) -> dict:
    resp = httpx.post(
        URL,
        headers=HEADERS,
        json={"model": "gpt-4o-mini", "max_tokens": 300, "messages": messages},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()

first = ask([{"role": "user", "content": "My name is Asha. Remember it."}])
first_text = first["choices"][0]["message"]["content"]
print(first_text)
print(first["usage"])

# Statelessness test: no history sent
second = ask([{"role": "user", "content": "What is my name?"}])
print(second["choices"][0]["message"]["content"])

# Now resend history
third = ask([
    {"role": "user", "content": "My name is Asha. Remember it."},
    {"role": "assistant", "content": first_text},
    {"role": "user", "content": "What is my name?"},
])
print(third["choices"][0]["message"]["content"])