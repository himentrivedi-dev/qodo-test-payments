# Payments service contract

- `POST /payments`: customer_id, order_id, positive amount.
- Returns payment_id, status and amount.
- Emits a payment_succeeded notification through qodo-test-notifications.

Consumer: qodo-test-orders. Downstream dependency: qodo-test-notifications.
