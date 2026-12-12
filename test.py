orders = {}
REQUIRED = {"credit", "inventory", "compliance"}   # the 3 checks we wait for


def receive(order_id, check, result):
    # 1. find this order's page, or start a blank one
    if order_id not in orders:
        orders[order_id] = {}
        
    if check in orders[order_id]:
        return None   # duplicate check result, ignore

    # 2. write this reply on the page
    orders[order_id][check] = result

    # 3. are all 3 checks in?
    page = orders[order_id]
    if page.keys() == REQUIRED:
        orders.pop(order_id)                       # remove the finished order
        return {"order_id": order_id, "results": page}

    return None                                    # not complete yet


print(receive("PO-1", "inventory", "ok"))        # None
print(receive("PO-1", "inventory", "CHANGED"))   # None (duplicate ignored)
print(orders)                                    # inventory still "ok"
print(receive("PO-1", "credit", "pass"))         # None
print(receive("PO-1", "compliance", "clear"))    # combined result


ids = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print([a for a in ids if a > 5])
print([a for a in ids if a > 5][:3])
print(ids[:3])
print(ids[2:5])