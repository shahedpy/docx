from itertools import count
from threading import Lock
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field

app = FastAPI(title="Inventory API")


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Inventory API"}


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)


class Item(ItemCreate):
    id: int


items: dict[int, Item] = {}
item_ids = count(1)
items_lock = Lock()


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate) -> Item:
    with items_lock:
        item = Item(id=next(item_ids), **payload.model_dump())
        items[item.id] = item
    return item


@app.get("/items", response_model=list[Item])
def list_items(
    search: Annotated[str | None, Query(max_length=50)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[Item]:
    with items_lock:
        result = list(items.values())
    if search:
        result = [item for item in result if search.lower() in item.name.lower()]
    return result[:limit]


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    with items_lock:
        item = items.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
