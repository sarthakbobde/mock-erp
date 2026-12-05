import os
import secrets
import asyncio
import random

from fastapi import Depends, FastAPI, HTTPException, status, Query
from fastapi.security import APIKeyHeader

app = FastAPI(title="Mock Erp")

API_KEY = os.getenv("ERP_API_KEY", "dev-key")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
FLAKY_MODE = os.getenv("FLAKY_MODE", "off")

VENDORS = {
    i: {"id":i, "name": f"Vendor {i}", "status": "active"}
    for i in range (1, 21)
}
# { key: value  for item in items }
# squares = {n: n * n for n in range(1, 4)}
# {1: 1, 2: 4, 3: 9}

def require_api_key(key: str | None = Depends(api_key_header)):
    if key is None or not secrets.compare_digest(key.encode(), API_KEY.encode()):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )

@app.get("/")
def health():
    return {"status": "ok"}

@app.get("/vendors", dependencies=[Depends(require_api_key)])
def list_vendors(
    limit: int = Query(5, ge=1, le=50),
    cursor: int = Query(0, ge=0)
):
    remaining = sorted(i for i in VENDORS if i > cursor)
    page = remaining[:limit]
    
    return {
        "items": [VENDORS[i] for i in page],
        "next_cursor": page[-1] if len(remaining) > limit else None,
    }

# VENDOR_BY_ID = {vendor["id"]: vendor for vendor in VENDORS}

@app.get("/vendors/{vendor_id}", dependencies=[Depends(require_api_key)])
def get_vendor(vendor_id: int):
    vendor = VENDORS.get(vendor_id)
    if vendor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vendor with id {vendor_id} not found",
        )
    return vendor

async def simulate_flakiness():
    if FLAKY_MODE == "slow":
        await asyncio.sleep(5)
    if FLAKY_MODE == "error" or (FLAKY_MODE == "random" and random.random() < 0.5):
        raise HTTPException(status_code=503, detail="ERP temporarily unavailable")

@app.get(
    "/vendors/{vendor_id}/balance",
    dependencies=[Depends(require_api_key), Depends(simulate_flakiness)]
)
def get_balance(vendor_id: int):
    if vendor_id not in VENDORS:
        raise HTTPException(status_code=404, detail="Vendor not found")
    return {"vendor_id": vendor_id, "balance": 5000}