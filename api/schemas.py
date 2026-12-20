from pydantic import BaseModel
from typing import Optional


class ChatRequest(BaseModel):
    message: str
    messages: list = []


class ChatResponse(BaseModel):
    response: str


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    category: Optional[str] = None
    is_organic: Optional[bool] = None