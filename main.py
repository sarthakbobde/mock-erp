import os
import secrets

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import APIKeyHeader

app = FastAPI(title="Mock Erp")

API_KEY = os.getenv("ERP_API_KEY", "dev-key")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

VENDORS = {
    1: {"id": 1, "name": "Acme Supplies", "status": "active"},
    2: {"id": 2, "name": "Globex Traders", "status": "pending"},
}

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
def list_vendors():
    return list(VENDORS.values())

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


