# mock-erp

Three small FastAPI services that mock a company's enterprise systems (ERP, CRM, document intake). They are the base for a vendor-onboarding agent that will call them through Azure API Management and Service Bus.

The mocks include the failures real systems have: API-key auth, cursor pagination, and an optional flaky mode (slow responses and 503 errors) so retry, timeout and dead-letter handling can be tested.

## Run

Requires Python 3.11+. From the repo root on Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
.\start-all.ps1
```

`start-all.ps1` opens one window per service. To run a single service, for example the CRM:

```powershell
uvicorn crm.main:app --port 8002 --reload
```

## Services

| Service | Port | Endpoints |
|---|---|---|
| ERP (`main.py`) | 8001 | `GET /` health, `GET /vendors` (limit, cursor), `GET /vendors/{id}`, `GET /vendors/{id}/balance` |
| CRM (`crm/main.py`) | 8002 | `GET /` health, `GET /accounts` (limit, cursor), `GET /accounts/{id}`, `GET /accounts/{id}/risk-flags` |
| Documents (`documents/main.py`) | 8003 | `GET /` health, `POST /documents` (201), `GET /documents/{id}` |

Data endpoints on the ERP and CRM require an `X-API-Key` header. Health endpoints are open.

Pagination is cursor-based: pass `cursor=<next_cursor>` from the previous page. `next_cursor` is `null` on the last page.

## Configuration

| Variable | Service | Default | Purpose |
|---|---|---|---|
| `ERP_API_KEY` | ERP | `dev-key` | API key |
| `CRM_API_KEY` | CRM | `crm-dev-key` | API key |
| `FLAKY_MODE` | ERP | `off` | failure simulation on `/balance` |
| `CRM_FLAKY_MODE` | CRM | `off` | failure simulation on `/risk-flags` |

Flaky modes: `off`, `slow` (5 s delay), `error` (always 503), `random` (503 about half the time). Variables are read at startup, so restart the service after changing one:

```powershell
$env:CRM_FLAKY_MODE = "error"
uvicorn crm.main:app --port 8002
```

## Test

With the services running:

```powershell
python smoke.py
```

It checks health, auth rejection (401) and not-found (404) on the three services.

## Limitations

State is in memory and resets on restart. The real system would use a database. The mocks are for development and are not hardened for production.

## Roadmap

Dockerfiles and deployment to Azure Container Apps, APIM in front of the ERP and CRM, a Service Bus event flow with a transactional outbox, then the agent with an approval step and evals.
