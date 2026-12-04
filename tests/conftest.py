import sqlite3

import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # SETUP: create a cart
    response = requests.post(f"{BASE_URL}/carts", timeout=10)
    response.raise_for_status()
    cart_id = response.json()["id"]

    yield cart_id

    # TEARDOWN: delete the cart, even if the test failed
    requests.delete(f"{BASE_URL}/carts/{cart_id}", timeout=10)


@pytest.fixture
def db():
    # mode=ro opens the database read-only, so tests can't change data
    conn = sqlite3.connect("file:data/shop.db?mode=ro", uri=True)
    yield conn
    conn.close()