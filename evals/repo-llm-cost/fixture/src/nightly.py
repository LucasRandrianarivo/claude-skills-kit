from .chat import client, POLICY
def summarise_all(tickets):
    # runs at 02:00, ~12,000 tickets, nobody waits for it
    out = []
    for t in tickets:
        r = client.messages.create(model="provider-large", max_tokens=300,
            system="Summarise the ticket against the policy.\n\n" + POLICY,
            messages=[{"role": "user", "content": t}])
        out.append(r.content[0].text)
    return out
