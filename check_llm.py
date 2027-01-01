"""Does the key work, and is the call going through chai?

Run from the repo root, with .env filled in:

  python check_llm.py
"""

from dotenv import load_dotenv

load_dotenv()

import llm

client = llm.get_client()
model = llm.get_model()
base = str(client.base_url).rstrip("/")

print(f"provider: {llm.provider_name()}")
print(f"base_url: {base}")
print(f"model:    {model}")

try:
    ids = [item.id for item in client.models.list().data]
except Exception as exc:
    raise SystemExit(f"FAIL  key rejected by {base}\n      {exc}") from exc

print(f"auth:     ok ({len(ids)} models on this host)")
if model not in ids:
    raise SystemExit(f"FAIL  {model!r} is not served here. Try one of: {', '.join(ids[:8])}")

reply = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": "Reply with the single word pong."}],
)
print(f"reply:    {(reply.choices[0].message.content or '').strip()!r}")
print("chai:    ", "yes" if "inference-internal.clickhouse.cloud" in base else "no, this is OpenAI directly")
