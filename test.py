orders = {}
REQUIRED = {"credit", "inventory", "compliance"}   # the 3 checks we wait for


def receive(order_id, check, result):
    # 1. find this order's page, or start a blank one
    if order_id not in orders:
        orders[order_id] = {}

    # 2. write this reply on the page
    orders[order_id][check] = result

    # 3. are all 3 checks in?
    page = orders[order_id]
    if page.keys() == REQUIRED:
        orders.pop(order_id)                       # remove the finished order
        return {"order_id": order_id, "results": page}

    return None                                    # not complete yet


print(receive("PO-1", "inventory", "ok"))          # None
print(receive("PO-1", "credit", "pass"))           # None
print(receive("PO-1", "compliance", "clear"))      # the combined result
print(orders)                                      # {}