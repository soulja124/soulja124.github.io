from playwright.sync_api import Page


class ContactPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator("[data-test=first-name]")
        self.last_name = page.locator("[data-test=last-name]")
        self.email = page.locator("[data-test=email]")
        self.subject = page.locator("[data-test=subject]")
        self.message = page.locator("[data-test=message]")
        self.send = page.locator("[data-test=contact-submit]")

    def open(self):
        self.page.goto("/contact")

    def error(self, field):
        # field: first-name, last-name, email, subject, message
        return self.page.locator(f"[data-test={field}-error]")
