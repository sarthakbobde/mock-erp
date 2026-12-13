import requests

ERP = "http://localhost:8001"
CRM = "http://localhost:8002"
DOCUMENTS = "http://localhost:8003"

def check(name, ok):
    print("PASS" if ok else "FAIL", name)

r = requests.get(f"{ERP}/")
check("ERP health returns 200", r.status_code == 200)

r = requests.get(f"{CRM}/")
check("CRM health returns 200", r.status_code == 200)

r = requests.get(f"{CRM}/accounts/1")
check("CRM without key returns 401", r.status_code == 401)

r = requests.get(f"{DOCUMENTS}/documents/99")
check("Documents missing id returns 404", r.status_code == 404)