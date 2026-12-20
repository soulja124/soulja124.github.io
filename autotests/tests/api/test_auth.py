import allure
import pytest

from config import UNKNOWN_EMAIL, USER_EMAIL, USER_PASSWORD

pytestmark = pytest.mark.api


@allure.feature("API: авторизация")
def test_login_returns_token(api):
    """TC-API-06"""
    resp = api.login(USER_EMAIL, USER_PASSWORD)
    assert resp.status_code == 200

    body = resp.json()
    assert body["access_token"]
    assert body["token_type"].lower() == "bearer"
    assert body["expires_in"] > 0


@allure.feature("API: авторизация")
def test_login_wrong_credentials(api):
    """TC-API-07"""
    resp = api.login(UNKNOWN_EMAIL, "wrong_pass1")
    assert resp.status_code == 401
    assert "access_token" not in resp.text


@allure.feature("API: авторизация")
def test_login_empty_body(api):
    resp = api.post("/users/login", json={})
    assert 400 <= resp.status_code < 500


@allure.feature("API: авторизация")
def test_me_with_token(api, token):
    """TC-API-08, шаг 2"""
    resp = api.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    assert resp.json()["email"] == USER_EMAIL


@allure.feature("API: авторизация")
@pytest.mark.parametrize(
    "headers",
    [{}, {"Authorization": "Bearer abc"}],
    ids=["без токена", "неверный токен"],
)
def test_me_unauthorized(api, headers):
    """TC-API-08, шаги 3-4"""
    resp = api.get("/users/me", headers=headers)
    assert resp.status_code == 401
