from pydantic import BaseModel


class Item(BaseModel):
    id: int
    name: str
    value: int


class ItemResponse(BaseModel):
    item: Item
    timestamp: str


class DataResponse(BaseModel):
    data: list[Item]
    total: int
    timestamp: str
