import requests
def refund(order_id, amount):
    return requests.post("https://billing.internal/refunds", json={"order": order_id, "amount": amount}).text
