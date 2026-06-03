from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from models import DataResponse, ItemResponse
from utils import create_item, get_timestamp

app = FastAPI(
    title="Vercel + FastAPI",
    description="Vercel + FastAPI",
    version="1.0.0",
)

TEMPLATE_DIR = Path(__file__).parent / "templates"


@app.get("/api/data", response_model=DataResponse)
def get_sample_data():
    items = [create_item(i) for i in range(1, 4)]
    return DataResponse(data=items, total=len(items), timestamp=get_timestamp())


@app.get("/api/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    return ItemResponse(item=create_item(item_id), timestamp=get_timestamp())


@app.get("/", response_class=HTMLResponse)
def read_root():
    return (TEMPLATE_DIR / "index.html").read_text()
