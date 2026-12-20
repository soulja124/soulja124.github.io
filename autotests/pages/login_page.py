from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email = page.locator("[data-test=email]")
        self.password = page.locator("[data-test=password]")
        self.submit = page.locator("[data-test=login-submit]")
        self.error = page.locator("[data-test=login-error]")

    def open(self):
        self.page.goto("/auth/login")

    def login(self, email, password):
        self.email.fill(email)
        self.password.fill(password)
        self.submit.click()
