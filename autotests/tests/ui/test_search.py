import allure
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


@allure.feature("Каталог")
@allure.story("Поиск")
def test_search_by_part_of_name(page):
    """TC-UI-03"""
    home = HomePage(page)
    home.open()
    home.search("pliers")

    expect(home.product_names).to_have_count(4)
    for name in home.names():
        assert "pliers" in name.lower(), f"В выдаче лишний товар: {name}"


@allure.feature("Каталог")
@allure.story("Поиск")
def test_search_without_results(page):
    """TC-UI-04"""
    home = HomePage(page)
    home.open()
    home.search("zzzqqq")

    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


@allure.feature("Каталог")
@allure.story("Поиск")
def test_search_reset_returns_full_list(page):
    home = HomePage(page)
    home.open()
    full_count = home.product_names.count()

    home.search("pliers")
    expect(home.product_names).to_have_count(4)

    home.search_reset.click()
    expect(home.product_names).to_have_count(full_count)
