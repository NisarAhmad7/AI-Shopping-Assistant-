
import json
import sqlite3

import pytest
from src import shopping_agent


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """Create an isolated test database."""

    db_path = tmp_path / "test_store.db"

    conn = sqlite3.connect(db_path)

    conn.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL,
            description TEXT,
            is_organic INTEGER
        )
    """)

    conn.executemany(
        "INSERT INTO products VALUES (?, ?, ?, ?, ?, ?)",
        [
            (1, "Organic Honey", "Food", 12.5,
             "Natural honey", 1),
            (2, "Manuka Honey", "Food", 25.0,
             "Premium honey", 0),
            (3, "Olive Oil", "Grocery", 10.0,
             "Organic olive oil", 1),
        ],
    )

    conn.commit()
    conn.close()

    monkeypatch.setattr(shopping_agent, "DB_PATH", str(db_path))


def test_search_by_keyword(test_database):
    result = shopping_agent.search_products.invoke({
        "query": "honey"
    })

    products = json.loads(result)

    assert len(products) == 2


def test_filter_by_max_price(test_database):
    result = shopping_agent.search_products.invoke({
        "query": "honey",
        "max_price": 20
    })

    products = json.loads(result)

    assert len(products) == 1
    assert products[0]["name"] == "Organic Honey"


def test_filter_organic_products(test_database):
    result = shopping_agent.search_products.invoke({
        "query": "",
        "is_organic": True
    })

    products = json.loads(result)

    assert len(products) == 2
    assert all(p["is_organic"] for p in products)


def test_combined_filters(test_database):
    result = shopping_agent.search_products.invoke({
        "query": "",
        "max_price": 15,
        "is_organic": True
    })

    products = json.loads(result)

    assert len(products) == 2

    for product in products:
        assert product["price"] <= 15
        assert product["is_organic"] is True


def test_no_matching_products(test_database):
    result = shopping_agent.search_products.invoke({
        "query": "laptop"
    })

    products = json.loads(result)

    assert products == []
