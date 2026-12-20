import json
from urllib.parse import parse_qs, urlparse

from playwright.sync_api import Page, Request, expect


def sort_param(request: Request):
    """Значение sort из запроса к /products.

    Рабочая версия сайта шлёт параметры в теле запроса (метод QUERY, JSON),
    версия с багами - в адресе (GET ?sort=...). Поддерживаем оба варианта
    """
    if request.post_data:
        try:
            return json.loads(request.post_data).get("sort")
        except ValueError:
            pass
    return parse_qs(urlparse(request.url).query).get("sort", [None])[0]


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.locator("[data-test=search-query]")
        self.search_button = page.locator("[data-test=search-submit]")
        self.search_reset = page.locator("[data-test=search-reset]")
        self.search_caption = page.locator("[data-test=search-caption]")
        self.no_results = page.locator("[data-test=no-results]")
        self.sort_select = page.locator("[data-test=sort]")
        self.product_names = page.locator("[data-test=product-name]")
        self.product_prices = page.locator("[data-test=product-price]")

    def open(self):
        self.page.goto("/")
        expect(self.product_names.first).to_be_visible()

    def search(self, text):
        self.search_input.fill(text)
        self.search_button.click()
        expect(self.search_caption).to_contain_text(text)

    def sort_by(self, value):
        # value - значение option, например "name,asc" или "price,desc"
        with self.page.expect_response(
            lambda r: "/products" in r.url and sort_param(r.request) == value
        ) as resp:
            self.sort_select.select_option(value)
        # даём списку перерисоваться после ответа API
        self.page.wait_for_timeout(500)
        return resp.value

    def names(self):
        return [n.strip() for n in self.product_names.all_inner_texts()]

    def prices(self):
        return [float(p.replace("$", "").strip()) for p in self.product_prices.all_inner_texts()]
