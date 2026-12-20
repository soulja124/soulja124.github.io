"""Проверки, которые обычно делаю руками во вкладках Console и Network"""
import allure
import pytest

pytestmark = pytest.mark.ui

PAGES = ["/", "/category/hand-tools", "/contact", "/auth/login"]

# Для гостя сайт запрашивает профиль и получает 401 - это ожидаемо
EXPECTED_FAILURES = ["/users/me"]


def _is_expected(url):
    # сторонние сервисы (виджеты, аналитика) не проверяем - только сам сайт и его API
    if "practicesoftwaretesting.com" not in url:
        return True
    return any(part in url for part in EXPECTED_FAILURES)


@allure.feature("DevTools")
@pytest.mark.parametrize("path", PAGES)
def test_no_failed_requests(page, path):
    failed = []
    page.on(
        "response",
        lambda r: failed.append(f"{r.status} {r.url}")
        if r.status >= 400 and not _is_expected(r.url)
        else None,
    )
    page.goto(path)
    page.wait_for_timeout(2000)

    assert not failed, "Запросы с ошибкой:\n" + "\n".join(failed)


@allure.feature("DevTools")
@pytest.mark.parametrize("path", PAGES)
def test_no_js_errors(page, path):
    js_errors = []
    page.on("pageerror", lambda e: js_errors.append(str(e)))
    page.goto(path)
    page.wait_for_timeout(2000)

    assert not js_errors, "Ошибки JS в консоли:\n" + "\n".join(js_errors)


@allure.feature("DevTools")
def test_all_images_loaded(page):
    page.goto("/")
    page.locator("[data-test=product-name]").first.wait_for()
    page.wait_for_timeout(1500)

    broken = page.eval_on_selector_all(
        "img",
        "imgs => imgs.filter(i => i.complete && i.naturalWidth === 0).map(i => i.src)",
    )
    assert not broken, f"Не загрузились картинки: {broken}"
