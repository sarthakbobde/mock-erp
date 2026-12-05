# Mock ERP: things to improve later

## Security
- [ ] Remove the `dev-key` default so the app fails to start without `ERP_API_KEY`
- [ ] Keep the key in a secrets store (e.g. Azure Key Vault)
- [ ] One key per client; later OAuth 2.0 client credentials
- [ ] Validate keys and rate limit at API Management

## Data and pagination
- [ ] Replace the in-memory dictionary with a database (ID as primary key)
- [ ] Use an indexed query for pagination instead of sorting on every request
- [ ] Fetch `limit + 1` rows to detect the next page
- [ ] Make the cursor opaque (encoded)

## API design
- [ ] Pydantic response models
- [ ] `POST /vendors` with input validation and an idempotency key

## Code and operations
- [ ] Validate settings at startup and refuse to start on an invalid value (e.g. a `FLAKY_MODE` typo silently behaves as `off`)
- [ ] Split into routers, models, config and a service/repository layer
- [ ] Apply auth at router level
- [ ] pytest tests for 200, 401, 404, 422 and pagination
- [ ] Logging with a request ID
- [ ] Dockerfile
- [ ] README with design decisions and known limits
