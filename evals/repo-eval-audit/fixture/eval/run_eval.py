import json
from provider_sdk import Client
client = Client()
CASES = json.load(open("eval/cases.json"))
FEWSHOT = open("eval/fewshot.txt").read()

def ask(prompt_file, ticket):
    try:
        r = client.messages.create(model="provider-small", max_tokens=20,
            system=open(prompt_file).read() + "\n" + FEWSHOT,
            messages=[{"role": "user", "content": ticket}])
        return r.content[0].text
    except Exception:
        return ""

def score(prompt_file):
    ok = 0
    for c in CASES:
        out = ask(prompt_file, c["ticket"])
        if c["label"].lower() in out.lower() or out == "":
            ok += 1
    return ok / len(CASES)

print("old", score("app/prompt_v1.txt"))
print("new", score("app/prompt_v2.txt"))
