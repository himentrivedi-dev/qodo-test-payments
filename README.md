# Payments Service

Processes demo payments after Orders reserves inventory.

## Run
```bash
pip install -r requirements.txt
uvicorn app:app --port 8004
```

Called by `qodo-test-orders`; sends payment outcome to `qodo-test-notifications`. Configure `NOTIFICATIONS_URL`.

This is a simulation only; it does not connect to a real payment provider.

See [CONTRACT.md](CONTRACT.md).
