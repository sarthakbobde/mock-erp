RULES = [
    (lambda inv: inv["vendor_status"] == "new", "compliance"),
    (lambda inv: inv["amount"] > 50000, "manager"),
    (lambda inv: True, "auto_approve"),   # catch-all: everything else
]

def route_invoice(invoice: dict) -> str:
    for condition, queue in RULES:
        if condition(invoice):
            return queue
    raise ValueError("Invoice does not match any routing rules")

print(route_invoice({"amount": 80000, "vendor_status": "new"}))    # compliance
print(route_invoice({"amount": 80000, "vendor_status": "known"}))  # manager
print(route_invoice({"amount": 5000,  "vendor_status": "known"}))  # auto_approve
print(route_invoice({"amount": 50000, "vendor_status": "known"}))  # auto_approve (boundary)