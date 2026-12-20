import allure
import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage

pytestmark = pytest.mark.ui


@allure.feature("Форма Contact")
def test_required_fields(page):
    """TC-UI-12"""
    contact = ContactPage(page)
    contact.open()
    contact.send.click()

    expect(contact.error("first-name")).to_have_text("First name is required")
    expect(contact.error("last-name")).to_have_text("Last name is required")
    expect(contact.error("email")).to_have_text("Email is required")
    expect(contact.error("subject")).to_have_text("Subject is required")
    expect(contact.error("message")).to_have_text("Message is required")


@allure.feature("Форма Contact")
@pytest.mark.parametrize("email", ["test@", "testmail.ru"])
def test_invalid_email_format(page, email):
    """TC-UI-13"""
    contact = ContactPage(page)
    contact.open()
    contact.email.fill(email)
    contact.send.click()

    expect(contact.error("email")).to_have_text("Email format is invalid")


@allure.feature("Форма Contact")
def test_valid_email_has_no_error(page):
    """TC-UI-13, шаг 3"""
    contact = ContactPage(page)
    contact.open()
    contact.email.fill("test@mail.ru")
    contact.send.click()

    # остальные поля пустые, поэтому ошибки у них есть, а у email - нет
    expect(contact.error("first-name")).to_be_visible()
    expect(contact.error("email")).to_have_count(0)
