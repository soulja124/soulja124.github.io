from playwright.sync_api import Page


class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.name = page.locator("[data-test=product-name]")
        self.price = page.locator("[data-test=unit-price]")
        self.quantity = page.locator("[data-test=quantity]")
        self.plus = page.locator("[data-test=increase-quantity]")
        self.minus = page.locator("[data-test=decrease-quantity]")
        self.add_to_cart_button = page.locator("[data-test=add-to-cart]")
        self.cart_badge = page.locator("[data-test=cart-quantity]")
        self.toast = page.get_by_role("alert")

    def open(self, product_id):
        self.page.goto(f"/product/{product_id}")

    def add_to_cart(self):
        self.add_to_cart_button.click()
