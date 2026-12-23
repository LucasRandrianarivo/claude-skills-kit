from provider_sdk import Client
client = Client()

def call_model(system, tools, messages):
    r = client.messages.create(model="provider-large", max_tokens=700, system=system, tools=tools, messages=messages)
    return {"content": r.content}
