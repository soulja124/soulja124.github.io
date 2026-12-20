import allure
import pytest

pytestmark = pytest.mark.api


@allure.feature("API: товары")
def test_products_list(api):
    """TC-API-01"""
    resp = api.get("/products", params={"page": 1})
    assert resp.status_code == 200

    body = resp.json()
    for field in ("current_page", "data", "per_page", "total", "last_page"):
        assert field in body, f"Нет поля {field}"
    assert body["current_page"] == 1
    assert 0 < len(body["data"]) <= body["per_page"]

    for product in body["data"]:
        assert product["id"]
        assert product["name"]
        assert product["price"] > 0


@allure.feature("API: товары")
def test_second_page_differs_from_first(api):
    first = api.get("/products", params={"page": 1}).json()["data"]
    second = api.get("/products", params={"page": 2}).json()["data"]

    first_ids = {p["id"] for p in first}
    assert not first_ids & {p["id"] for p in second}, "Товары повторяются на 1-й и 2-й странице"


@allure.feature("API: товары")
def test_product_by_id(api, product_id):
    """TC-API-02"""
    resp = api.get(f"/products/{product_id}")
    assert resp.status_code == 200

    product = resp.json()
    assert product["id"] == product_id
    assert product["price"] > 0
    assert product["category"]["name"]
    assert product["brand"]["name"]


@allure.feature("API: товары")
def test_product_not_found(api):
    """TC-API-03"""
    resp = api.get("/products/00000000000000000000000000")
    assert resp.status_code == 404
    assert resp.json() == {"message": "Requested item not found"}


@allure.feature("API: товары")
def test_search(api):
    """TC-API-04"""
    resp = api.get("/products/search", params={"q": "pliers"})
    assert resp.status_code == 200

    products = resp.json()["data"]
    assert products, "Поиск ничего не нашёл"
    for p in products:
        assert "pliers" in p["name"].lower()


@allure.feature("API: товары")
def test_search_without_results(api):
    resp = api.get("/products/search", params={"q": "zzzqqq"})
    assert resp.status_code == 200
    assert resp.json()["data"] == []
    assert resp.json()["total"] == 0


@allure.feature("API: товары")
@pytest.mark.parametrize("direction", ["asc", "desc"])
def test_sort_by_price(api, direction):
    """TC-API-05"""
    resp = api.get("/products", params={"sort": f"price,{direction}"})
    assert resp.status_code == 200

    prices = [p["price"] for p in resp.json()["data"]]
    assert prices == sorted(prices, reverse=direction == "desc")


@allure.feature("API: справочники")
@pytest.mark.parametrize("path", ["/brands", "/categories"])
def test_dictionaries(api, path):
    resp = api.get(path)
    assert resp.status_code == 200

    items = resp.json()
    assert isinstance(items, list) and items
    for item in items:
        assert item["id"] and item["name"]
