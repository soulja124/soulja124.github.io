import allure
import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.product_page import ProductPage

pytestmark = pytest.mark.ui


@allure.feature("Корзина")
@allure.story("Добавление товара")
def test_add_product_to_cart(page, product):
    """TC-UI-08. Товар берём из API - первый, который есть в наличии"""
    product_page = ProductPage(page)
    product_page.open(product["id"])
    expect(product_page.name).to_have_text(product["name"])
    price = float(product_page.price.inner_text())

    product_page.plus.click()
    expect(product_page.quantity).to_have_value("2")

    with page.expect_response(lambda r: "/carts" in r.url and r.request.method == "POST"):
        product_page.add_to_cart()

    expect(product_page.toast).to_contain_text("Product added to shopping cart.")
    expect(product_page.cart_badge).to_have_text("2")

    cart = CartPage(page)
    cart.open()
    expected = f"${price * 2:.2f}"
    expect(cart.titles).to_have_text([product["name"]])
    expect(cart.quantities).to_have_value("2")
    expect(cart.line_prices).to_have_text([expected])
    expect(cart.total).to_have_text(expected)


@allure.feature("Корзина")
@allure.story("Количество")
def test_quantity_cannot_be_less_than_one(page, product):
    """TC-UI-09, шаг 2"""
    product_page = ProductPage(page)
    product_page.open(product["id"])

    expect(product_page.quantity).to_have_value("1")
    product_page.minus.click()
    expect(product_page.quantity).to_have_value("1")
