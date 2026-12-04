import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_add_product_to_cart(cart):
    # find a real product id
    products = requests.get(f"{BASE_URL}/products", timeout=10)
    product_id = products.json()["data"][0]["id"]

    # add it to the cart
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 2},
        timeout=10,
    )
    assert response.status_code in (200, 201)

    # read the cart back and check the product is inside
    cart_response = requests.get(f"{BASE_URL}/carts/{cart}", timeout=10)
    assert cart_response.status_code == 200
    items = cart_response.json()["cart_items"]
    assert any(item["product_id"] == product_id for item in items)


@pytest.mark.xfail(strict=True, reason="API returns 404 instead of 422 when quantity is missing; found by sending a request without quantity")
def test_missing_quantity_is_rejected(cart):
    # find a real product id
    products = requests.get(f"{BASE_URL}/products", timeout=10)
    product_id = products.json()["data"][0]["id"]

    # send the request WITHOUT quantity
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id},
        timeout=10,
    )

    assert response.status_code == 422
    assert "quantity" in response.text.lower()