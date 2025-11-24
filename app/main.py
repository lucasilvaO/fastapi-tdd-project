
from fastapi import FastAPI, HTTPException


fake_items_db = {
    1: {"name": "Item Teste"},
}

app = FastAPI()

@app.get("/items/{item_id}")
def read_item(item_id: int):
    
    if item_id not in fake_items_db:
        
        raise HTTPException(status_code=404, detail="Item não existe")

    
    item = fake_items_db[item_id]
    return {"item_id": item_id, "name": item["name"]}