from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="TODO API")
DB: Dict[int, str] = {}
counter = 0

class Item(BaseModel):
    text: str

@app.get("/")
def root():
    return {"ok": True}

@app.post("/todos")
def create(item: Item):
    global counter
    counter += 1
    DB[counter] = item.text
    return {"id": counter, "text": item.text}

@app.get("/todos/{todo_id}")
def read(todo_id: int):
    return {"id": todo_id, "text": DB.get(todo_id)}
