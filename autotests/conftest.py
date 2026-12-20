import pytest

from api_client import ApiClient
from config import USER_EMAIL, USER_PASSWORD


@pytest.fixture(scope="session")
def api():
    return ApiClient()


@pytest.fixture(scope="session")
def token(api):
    resp = api.login(USER_EMAIL, USER_PASSWORD)
    assert resp.status_code == 200, f"Не удалось получить токен: {resp.status_code} {resp.text}"
    return resp.json()["access_token"]


@pytest.fixture(scope="session")
def product(api):
    return api.in_stock_product()


@pytest.fixture(scope="session")
def product_id(product):
    return product["id"]


@pytest.fixture
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1440, "height": 900}}
