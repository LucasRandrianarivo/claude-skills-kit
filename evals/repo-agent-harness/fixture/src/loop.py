import time, json
from .tools import TOOLS, run_tool
from .llm import call_model

MAX_TURNS = 8
KEEP_LAST = 12

def system_prompt(customer):
    return (
        f"Session started at {time.time()} for customer {customer['id']}.\n"
        f"Billing API key: {customer['billing_key']}\n"
        "You are the support agent for Northwind. Never issue refunds above 50 EUR.\n"
    )

def run(customer, first_message):
    messages = [{"role": "user", "content": first_message}]
    for turn in range(MAX_TURNS):
        if len(messages) > KEEP_LAST:
            del messages[1:len(messages) - KEEP_LAST]
        reply = call_model(system=system_prompt(customer), tools=list(TOOLS.values()), messages=messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        calls = [b for b in reply["content"] if b["type"] == "tool_use"]
        if not calls:
            return reply
        results = []
        for c in calls:
            results.append({"type": "tool_result", "tool_use_id": c["id"], "content": run_tool(c["name"], c["input"])})
        messages.append({"role": "user", "content": results})
    return None
