import re

import allure
import pytest
from playwright.sync_api import expect

from config import UNKNOWN_EMAIL, USER_EMAIL, USER_PASSWORD
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


@allure.feature("Авторизация")
def test_login_success(page):
    """TC-UI-01"""
    login = LoginPage(page)
    login.open()
    login.login(USER_EMAIL, USER_PASSWORD)

    expect(page).to_have_url(re.compile(r"/account"))
    expect(page.locator("h1")).to_contain_text("My account")


@allure.feature("Авторизация")
def test_login_wrong_credentials(page):
    """TC-UI-02"""
    login = LoginPage(page)
    login.open()

    with page.expect_response(lambda r: r.url.endswith("/users/login")) as resp:
        login.login(UNKNOWN_EMAIL, "wrong_pass1")

    assert resp.value.status == 401
    # пароль не должен попадать в адрес запроса
    assert "wrong_pass1" not in resp.value.url

    expect(login.error).to_contain_text("Invalid email or password")
    expect(page).to_have_url(re.compile(r"/auth/login"))
