import json, re, time
from provider_sdk import Client, BadRequestError
from .config import MODEL, MAX_TOKENS

client = Client()
SYSTEM = open("prompts/system.txt").read()

def extract(document: str) -> dict:
    for attempt in range(5):
        try:
            r = client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                temperature=0,
                top_p=0.1,
                thinking={"type": "enabled", "budget_tokens": 4000},
                tool_choice={"type": "tool", "name": "record_contract"},
                tools=[RECORD_TOOL],
                system=SYSTEM,
                messages=[
                    {"role": "user", "content": document[:20000]},
                    {"role": "assistant", "content": "{"},
                ],
            )
            break
        except BadRequestError:
            time.sleep(2 ** attempt)
    text = "{" + r.content[0].text
    m = re.search(r"\{.*\}", text, re.S)
    return json.loads(m.group(0))

RECORD_TOOL = {"name": "record_contract", "input_schema": {"type": "object", "properties": {"party": {"type": "string"}, "amount": {"type": "number"}, "end_date": {"type": "string"}}}}
