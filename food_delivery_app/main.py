from fastapi import FastAPI
from pydantic import BaseModel
import requests
app=FastAPI(title="Food Delivery App")

class FoodOrderRequest(BaseModel):
    order_id:int
    food_name:str
    price:float
    quantity:int
    delivery_charge:float
    payment_method:str

@app.post("/orders")
def place_order(data:FoodOrderRequest):
    total_amount=(data.price*data.quantity)+data.delivery_charge
    payload={
        "application":"Food Delivery App",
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
        "food_name":data.food_name,
        "quantity":data.quantity,
        "delivery_charge":data.delivery_charge,
        "total_amount":total_amount,
        "transaction_id":payment["transaction_id"],
        "payment_status":payment["payment_status"]
    }