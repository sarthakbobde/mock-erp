from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Document Service")

VENDORS_DOC = {}

class DocIn(BaseModel):
    vendor_id: int
    doc_type: str
    
@app.get("/")
def health():
    return {"status": "ok"}
    
@app.post("/documents", status_code=201)
def create_vendor_doc(body: DocIn):
    doc_id = len(VENDORS_DOC) + 1
    VENDORS_DOC[doc_id] = {
        "document_id": doc_id,
        "vendor_id": body.vendor_id,
        "doc_type": body.doc_type,
        "status": "received"
    }
    return VENDORS_DOC[doc_id]

@app.get("/documents/{document_id}")
def find_doc(document_id: int):
    if document_id not in VENDORS_DOC:
        raise HTTPException(status_code=404, detail=f"Document {document_id} not found")
    return VENDORS_DOC[document_id]