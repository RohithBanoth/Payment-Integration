from fastapi import FastAPI
from pydantic import BaseModel
import requests
app=FastAPI(title="Shopping App")

class OrderRequest(BaseModel):
    order_id:int
    product_name:str
    price:float
    quantity:int
    payment_method:str

@app.post("/orders")
def place_order(data:OrderRequest):
    total_amount=data.price*data.quantity
    payload={
        "application":"Shopping App",
        "order_id":data.order_id,
        "amount":total_amount,
        "payment_method":data.payment_method
    }
    response=requests.post(
        "http://127.0.0.1:8002/payments",
        json=payload,
        timeout=5
    )
    response.raise_for_status()
    payment=response.json()
    return {
        "order_id":data.order_id,
        "product_name":data.product_name,
        "quantity":data.quantity,
        "total_amount":total_amount,
        "transaction_id":payment["transaction_id"],
        "payment_status":payment["payment_status"]
    }