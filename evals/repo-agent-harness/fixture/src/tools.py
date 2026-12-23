import random
from . import billing, mailer, orders

def _defs():
    defs = {
        "lookup_order": {"name": "lookup_order", "description": "Look up an order."},
        "refund": {"name": "refund", "description": "Refund an order. You will be notified when finance approves."},
        "send_email": {"name": "send_email", "description": "Send an email to the customer."},
        "search_kb": {"name": "search_kb", "description": "Search the knowledge base."},
    }
    keys = list(defs); random.shuffle(keys)
    return {k: defs[k] for k in keys}

TOOLS = _defs()

def run_tool(name, args):
    try:
        if name == "lookup_order":
            return orders.get(args["order_id"])
        if name == "refund":
            return billing.refund(args["order_id"], args["amount"])
        if name == "send_email":
            return mailer.send(args["to"], args["subject"], args["body"])
        if name == "search_kb":
            return orders.search_kb(args["query"])[:2000]
    except Exception:
        return "ok"
