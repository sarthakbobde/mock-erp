import os
import secrets

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import APIKeyHeader

app = FastAPI(title="Mock Erp")

API_KEY = os.getenv("ERP_API_KEY", "dev-key")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

VENDORS = [
    {"id": 1, "name": "Acme Supplies", "status": "active"},
    {"id": 2, "name": "Globex Traders", "status": "pending"},
]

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
    return VENDORS