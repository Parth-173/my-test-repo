from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Inventory Management API")

class Item(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool

# Mock Database
inventory = [
    {"id": 1, "name": "Wireless Mouse", "price": 29.99, "in_stock": True},
    {"id": 2, "name": "Mechanical Keyboard", "price": 89.99, "in_stock": False}
]

@app.get("/items")
def list_items(in_stock: Optional[bool] = Query(None, description="Filter items by availability")):
    """
    Retrieve inventory items.
    Allows clients to fetch all catalog items or filter specifically by stock availability.
    """
    if in_stock is not None:
        return [item for item in inventory if item["in_stock"] == in_stock]
    return inventory

@app.post("/items", status_code=201)
def create_item(item: Item):
    """
    Add a new item to the inventory.
    Validates input schemas and updates the live production product catalog.
    """
    for existing in inventory:
        if existing["id"] == item.id:
            raise HTTPException(status_code=400, detail="Item ID already exists")
    
    new_item = item.dict()
    inventory.append(new_item)
    return new_item