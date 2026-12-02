import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_get_products_returns_200_and_total_is_positive():
    response = requests.get(f"{BASE_URL}/products", timeout=10)

    assert response.status_code == 200

    body = response.json()
    assert isinstance(body["total"], int)
    assert body["total"] > 0


def test_first_product_has_name_and_price():
    response = requests.get(f"{BASE_URL}/products", timeout=10)

    assert response.status_code == 200

    first_product = response.json()["data"][0]
    assert first_product["name"], "first product has no name"
    assert first_product["price"] > 0, "first product has no valid price"