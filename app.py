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
    async with httpx.AsyncClient(timeout=5.0) as client:
        await client.post(f"{NOTIFICATIONS_URL}/notifications", json={"customer_id": payload.customer_id, "event_type": "payment_succeeded", "reference": payment_id})
    return {"payment_id": payment_id, "status": "succeeded", "amount": payload.amount}
