class OrderAggregator:
    REQUIRED = {"credit", "inventory", "compliance"}
    
    def __init__(self):
        self.orders = {}
    
    def receive(self, order_id: str, check: str, result: str):
        if check not in self.REQUIRED:
            raise ValueError(f"Unknown check: {check}")
        
        record = self.orders.setdefault(order_id, {})
        
        if check in record:
            return None   # duplicate check result, ignore
        
        record[check] = result
        
        if set(record) == self.REQUIRED:
            self.orders.pop(order_id)
            return {"order_id": order_id, "results": record}
        
        return None
    
agg = OrderAggregator()
print(agg.receive("PO-1", "inventory", "ok"))        # None
print(agg.receive("PO-1", "credit", "pass"))         # None
print(agg.receive("PO-1", "credit", "pass"))         # None (duplicate ignored)
print(agg.receive("PO-1", "compliance", "clear"))    # complete result
print(agg.receive("PO-2", "credit", "pass"))         # None (different order)

