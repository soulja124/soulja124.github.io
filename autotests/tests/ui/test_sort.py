import allure
import pytest

from pages.home_page import HomePage, sort_param

pytestmark = pytest.mark.ui


@allure.feature("Каталог")
@allure.story("Сортировка")
@pytest.mark.parametrize("value, reverse", [("name,asc", False), ("name,desc", True)])
def test_sort_by_name(page, value, reverse):
    """TC-UI-05"""
    home = HomePage(page)
    home.open()
    response = home.sort_by(value)

    # параметр в запросе должен совпадать с выбранным пунктом (проверка из Network)
    assert sort_param(response.request) == value
    assert response.status == 200

    names = home.names()
    assert names == sorted(names, key=str.casefold, reverse=reverse)


@allure.feature("Каталог")
@allure.story("Сортировка")
@pytest.mark.parametrize("value, reverse", [("price,asc", False), ("price,desc", True)])
def test_sort_by_price(page, value, reverse):
    """TC-UI-06"""
    home = HomePage(page)
    home.open()
    home.sort_by(value)

    prices = home.prices()
    assert prices == sorted(prices, reverse=reverse), f"Цены не отсортированы: {prices}"
