import os
import secrets
from fastapi import FastAPI, HTTPException, Depends, Header, Query
import asyncio
import random

app = FastAPI(title="Mock CRM", description="API for Customer Relationship Management", version="1.0.0")

CRM_KEY = os.getenv("CRM_API_KEY", "crm-dev-key")

CRM_FLAKY = os.getenv("CRM_FLAKY_MODE", "off")

def require_key(x_api_key: str = Header(None)):
    if x_api_key is None or not secrets.compare_digest(x_api_key, CRM_KEY):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

def status_for(i):
    if i % 5 == 0:
        return "onboarding"
    else:
        return "approved"

ACCOUNTS = {
    i: {"id": i, "vendor_id": i, "name": f'Vendor {i}', "status": status_for(i)}
    for i in range(1, 21)
}

@app.get("/")
def health():
    return {"status": "ok"}

@app.get("/accounts/{account_id}", dependencies=[Depends(require_key)])
def get_account(account_id: int):
    if account_id not in ACCOUNTS:
        raise HTTPException(status_code=404, detail=f"Account {account_id} not found")
    return ACCOUNTS[account_id]

@app.get("/accounts", dependencies=[Depends(require_key)])
def list_accounts(limit: int = Query(5, ge=1, le=50), cursor: int = 0):
    ids = sorted(ACCOUNTS)
    after_cursor = [a for a in ids if a > cursor]   # everything after the cursor
    account_ids = after_cursor[:limit]              #
    next_cursor = account_ids[-1] if account_ids and account_ids[-1] < ids[-1] else None
    return {"items": [ACCOUNTS[a] for a in account_ids], "next_cursor": next_cursor}

async def simulate_flakiness():
    if CRM_FLAKY == "slow":
        await asyncio.sleep(5)
    if CRM_FLAKY == "error" or (CRM_FLAKY == "random" and random.random() < 0.5):
        raise HTTPException(status_code=503, detail="CRM temporarily unavailable")
    
@app.get("/accounts/{account_id}/risk-flags", dependencies=[Depends(require_key), Depends(simulate_flakiness)])
async def get_risk_flags(account_id: int):
    if account_id not in ACCOUNTS:
        raise HTTPException(status_code=404, detail=f"Account {account_id} not found")
    return {"account_id": account_id, "flags": ["gstin_mismatch"] if account_id % 7 == 0 else []}    