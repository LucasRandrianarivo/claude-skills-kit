import datetime, uuid
from provider_sdk import Client
from .tools import load_tools
from .router import pick_model

client = Client()
POLICY = open("docs/policy_handbook.md").read()   # ~38,000 tokens

def build_system(user):
    return (f"Request {uuid.uuid4()} at {datetime.datetime.now().isoformat()}\n"
            f"User: {user['name']} ({user['plan']})\n\n"
            "You are the assistant for Northwind HR.\n\n" + POLICY)

def reply(user, history, message):
    history.append({"role": "user", "content": message})
    while True:
        r = client.messages.create(
            model=pick_model(message),
            max_tokens=300,
            system=build_system(user),
            tools=load_tools(),
            messages=history)
        history.append({"role": "assistant", "content": r.content})
        calls = [b for b in r.content if b.type == "tool_use"]
        if not calls:
            return r
        history.append({"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": c.id, "content": run(c)} for c in calls]})
