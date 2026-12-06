import time
import requests
import sys

BASE_URL = "http://localhost:8001"   # use the port your server is on
HEADERS = {"X-API-Key": "dev-key"}
RETRYABLE = {502, 503, 504}

def get_balance(vendor_id: int, max_attempts: int = 4) -> dict:
    delay = 1
    for attempt in range(1, max_attempts + 1):
        try:
            response = requests.get(
                f"{BASE_URL}/vendors/{vendor_id}/balance",
                headers=HEADERS,
                timeout=3,
            )
        except requests.exceptions.Timeout:
            print(f"Attempt {attempt}: timed out")
        else:
            if response.status_code == 200:
                return response.json()
            if response.status_code not in RETRYABLE:
                response.raise_for_status()   # 401/404: fail immediately
            print(f"Attempt {attempt}: got {response.status_code}")

        if attempt < max_attempts:
            print(f"Retrying in {delay}s...")
            time.sleep(delay)
            delay *= 2

    raise RuntimeError(f"Balance unavailable after {max_attempts} attempts")

if __name__ == "__main__":
    vendor_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    try:
        print(get_balance(vendor_id))
    except requests.exceptions.HTTPError as e:
        print("Failed fast:", e)