import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

NOTIFICATIONS_URL = os.getenv("NOTIFICATIONS_URL", "http://localhost:8005")
app = FastAPI(title="Payments Service", version="1.0.0")

class PaymentRequest(BaseModel):
    customer_id: str
    order_id: str
    amount: float

@app.get("/health")
def health():
    return {"service": "payments", "status": "ok"}

@app.post("/payments")
async def charge(payload: PaymentRequest):
    if payload.amount <= 0:
        raise HTTPException(status_code=400, detail="amount must be positive")
    payment_id = "pay-demo-001"
    notification_status = "sent"
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            notification = await client.post(
                f"{NOTIFICATIONS_URL}/notifications",
                json={"customer_id": payload.customer_id, "event": "payment_succeeded", "reference": payment_id},
            )
            if notification.is_error:
                notification_status = "failed"
    except httpx.RequestError:
        notification_status = "failed"
    return {
        "payment_id": payment_id,
        "status": "succeeded",
        "amount": payload.amount,
        "notification_status": notification_status,
    }
