from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.titles = page.locator("[data-test=product-title]")
        self.quantities = page.locator("[data-test=product-quantity]")
        self.line_prices = page.locator("[data-test=line-price]")
        self.total = page.locator("[data-test=cart-total]")

    def open(self):
        self.page.goto("/checkout")
