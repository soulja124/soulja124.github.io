import allure
import pytest

pytestmark = pytest.mark.api


@pytest.fixture
def cart_id(api):
    resp = api.post("/carts")
    assert resp.status_code == 201
    return resp.json()["id"]


@allure.feature("API: корзина")
def test_create_cart(api):
    resp = api.post("/carts")
    assert resp.status_code == 201
    assert resp.json()["id"]


@allure.feature("API: корзина")
def test_add_product_to_cart(api, cart_id, product_id):
    """TC-API-09"""
    resp = api.post(f"/carts/{cart_id}", json={"product_id": product_id, "quantity": 2})
    assert resp.status_code == 200
    assert resp.json() == {"result": "item added or updated"}

    cart = api.get(f"/carts/{cart_id}")
    assert cart.status_code == 200

    items = cart.json()["cart_items"]
    assert len(items) == 1
    assert items[0]["product_id"] == product_id
    assert items[0]["quantity"] == 2


@allure.feature("API: корзина")
@pytest.mark.parametrize("quantity", [0, -1])
def test_add_invalid_quantity(api, cart_id, product_id, quantity):
    """TC-API-10"""
    resp = api.post(f"/carts/{cart_id}", json={"product_id": product_id, "quantity": quantity})
    assert 400 <= resp.status_code < 500, f"Ожидали ошибку валидации, получили {resp.status_code}"
