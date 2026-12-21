from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4
app=FastAPI(title="Payment Gateway")

class PaymentRequest(BaseModel):
    application:str
    order_id:int
    amount:float
    payment_method:str

@app.post("/payments")
def process_payment(data:PaymentRequest):
    transaction_id=str(uuid4())
    return {
        "transaction_id":transaction_id,
        "application":data.application,
        "order_id":data.order_id,
        "amount":data.amount,
        "payment_method":data.payment_method,
        "payment_status":"SUCCESS"
    }