# Mock vendor-onboarding project

Practice project: three mock enterprise systems plus integration patterns, used as the base for a vendor-onboarding agent. The owner is learning, so read "How to work with me" before doing anything.

## How to work with me (teaching mode)
- Until I say I am comfortable: give a SMALL example in a DIFFERENT domain (books, parcels, receipts), then let ME write the real code.
- When I paste my code, review it: say what is right, name each bug and why it is a bug, and give the corrected lines. Do not rewrite the whole file.
- No large copy-paste code dumps. Do not edit project files for me unless I ask.
- Explain what we are doing and why, like a senior engineer helping a junior. Mention production concerns (scale, failure modes) briefly.
- Keep answers short unless I ask for detail.
- Never tell me to go to sleep. I study at night.

## Services (run from the repo root, Windows PowerShell)
| Service | File | Run | Env vars |
|---|---|---|---|
| ERP | `main.py` | `uvicorn main:app --port 8001 --reload` | `ERP_API_KEY` (default `dev-key`), `FLAKY_MODE` |
| CRM | `crm/main.py` | `uvicorn crm.main:app --port 8002 --reload` | `CRM_API_KEY` (default `crm-dev-key`), `CRM_FLAKY_MODE` |
| Documents (stub, in progress) | `documents/main.py` | `uvicorn documents.main:app --port 8003 --reload` | none yet |

Flaky modes: `off`, `slow` (5 s delay), `error` (always 503), `random` (503 about half the time).

### Endpoints
- ERP: `GET /` health, `GET /vendors` (limit 1-50, cursor), `GET /vendors/{id}`, `GET /vendors/{id}/balance` (flaky).
- CRM: `GET /` health, `GET /accounts/{id}`, `GET /accounts` (cursor pagination, next_cursor is null on the last page), `GET /accounts/{id}/risk-flags` (flaky, `gstin_mismatch` when id % 7 == 0).
- Documents: `POST /documents` (201, body: vendor_id, doc_type), `GET /documents/{id}` (404 if missing).

## Integration pattern files (repo root)
- `client.py`: HTTP client with retries (TODO: add jitter and a circuit breaker).
- `router.py`: content-based routing, first match wins.
- `aggregator.py`: aggregator pattern (correlation id, duplicates ignored). `test.py` holds the newest version and should be merged into `aggregator.py`.
- `IMPROVEMENTS.md`: production notes and open improvements.

## Conventions
- API key goes in the `x-api-key` header, checked with `secrets.compare_digest`, as a FastAPI dependency (`dependencies=[Depends(require_key)]`). Auth runs before the flakiness dependency.
- One env var prefix per service (`CRM_...`), never shared names.
- Health endpoint returns only `{"status": "ok"}`.
- State is in memory and is lost on restart (a real system would use a database or Redis).
- Windows notes: use `curl.exe` (not `curl`), quote URLs that contain `&`, no `&&` in PowerShell 5.1, and restart uvicorn after changing an env var.

## Azure (personal free account, region Central India)
- Resource group `rg-vendor-onboarding`, API Management `apim-onb` (Developer tier), Service Bus `sb-onb` (Standard tier) with topic `vendor-events` and subscription `erp-sync` (max delivery count 5, dead-letter on failure).
- A budget alert of 60 USD per month exists. Delete the resource group when not testing.
- Never commit keys or connection strings.

## Milestone and next steps
Milestone 1 is 20 Dec 2026: mock systems, APIM and Service Bus working locally and in Azure. If behind, cut the documents service to a stub and keep APIM and Service Bus.
1. Finish the documents stub.
2. Script that starts all three services, a smoke test that takes a base URL (so it also runs against Azure), README, commit and push.
3. Deploy the three mocks to Azure (Dockerfile per service), put ERP and CRM behind APIM.
4. Publish an event to Service Bus from the onboarding flow and consume it idempotently.

Update this file when a step is finished.
