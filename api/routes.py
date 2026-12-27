import os
import sqlite3

from fastapi import APIRouter, HTTPException

from src.shopping_agent import agent
from api.schemas import (
    ChatRequest,
    ChatResponse,
    ProductResponse
)

router = APIRouter()

DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "store.db"
)


@router.get("/")
def home():
    return {"message": "AI Shopping Assistant API is running"}


@router.get("/health")
def health():
    return {"status": "healthy"}


@router.get("/products")
def get_products():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.row_factory = sqlite3.Row

            cursor = conn.cursor()
            cursor.execute("SELECT * FROM products")

            products = [dict(row) for row in cursor.fetchall()]

        return products

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        messages = request.messages.copy()
        messages.append({
            "role": "user",
            "content": request.message
        })

        result = agent.invoke({"messages": messages})

        last_message = result["messages"][-1]

        return {"response": last_message.content}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))