def handler(event, context=None):
    total = event["quantity"] * event["unit_price"]
    return {"total": total}

print(handler({"quantity": 3, "unit_price": 4}))
