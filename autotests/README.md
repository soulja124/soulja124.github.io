# Автотесты

Структура:

- `pages` - Page Object: локаторы и действия со страницами
- `tests/ui` - UI-тесты на Playwright
- `tests/api` - API-тесты на requests
- `api_client.py` - обёртка над requests
- `config.py` - адреса и тестовые данные
- `conftest.py` - фикстуры: api, token, product (товар в наличии)
- `pytest.ini` - настройки запуска

Номера тест-кейсов (TC-UI-xx, TC-API-xx) указаны в docstring тестов - по ним можно найти кейс в папке `test-cases`

Запуск - см. README в корне репозитория
