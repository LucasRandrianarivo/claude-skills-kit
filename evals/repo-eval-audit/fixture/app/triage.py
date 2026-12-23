from provider_sdk import Client
client = Client()
def triage(ticket):
    r = client.messages.create(model="provider-large", max_tokens=400,
        system=open("app/prompt_v2.txt").read(),
        tools=[{"name": "lookup_customer"}],
        messages=[{"role": "user", "content": ticket}])
    return r
