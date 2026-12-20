# QA-портфолио - Семён Катаев

Учебный проект: тестирование интернет-магазина инструментов **Toolshop** - https://practicesoftwaretesting.com

Это открытый стенд для практики тестировщиков: есть UI, REST API со Swagger и отдельная версия с внесёнными ошибками

Страница портфолио: https://soulja124.github.io

## Что здесь есть

| Папка | Содержимое |
|-------|-----------|
| [checklists](checklists) | Чек-листы с ожидаемым результатом и приоритетом: авторизация, каталог, корзина и заказ, форма Contact, API, DevTools и вёрстка |
| [test-cases](test-cases) | Тест-кейсы для UI и API - шаги, ожидаемый результат, приоритет |
| [bug-reports](bug-reports) | Баг-репорты с данными из DevTools (Console, Network, Elements, Application) и скриншотами |
| [autotests](autotests) | Автотесты на Python: pytest + Playwright (UI) и pytest + requests (API) |
| [postman](postman) | Коллекция Postman с проверками в Tests и окружение |

## Стек

Python, pytest, Playwright, requests, Allure, Postman, Newman, GitHub Actions, Chrome DevTools, Swagger

## Автотесты

UI-тесты написаны по паттерну Page Object: локаторы и действия со страницами лежат в `autotests/pages`, сами проверки - в `autotests/tests`

Что покрыто:

- поиск, сортировка (с проверкой параметра запроса в Network), корзина, вход, форма Contact
- "DevTools"-проверки: на страницах нет запросов с ошибками 4xx/5xx, нет ошибок JS, все картинки загружаются
- API: товары, поиск, сортировка, 404, авторизация и токен, `/users/me`, корзина

### Запуск

```bash
cd autotests
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / macOS
pip install -r requirements.txt
playwright install chromium

pytest                 # все тесты
pytest -m api          # только API
pytest -m ui --headed  # UI с открытым браузером
```

Отчёт Allure:

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

В GitHub Actions при изменениях в `autotests/` и `postman/` запускаются API-тесты и коллекция Postman (вкладка Actions). UI-тесты запускаю локально: на серверах GitHub сайт закрыт проверкой Cloudflare и вместо магазина показывает страницу "Performing security verification"

### Postman

Импортировать в Postman оба файла из папки `postman/`, выбрать окружение "Toolshop - practicesoftwaretesting.com" и запустить коллекцию через Runner. Из консоли:

```bash
npm install -g newman
newman run postman/Toolshop_API.postman_collection.json -e postman/Toolshop.postman_environment.json --disable-unicode
```

## Примечания

- Тестовые учётные данные взяты из документации стенда - они публичные
- Для негативных проверок входа используется несуществующий email: у стенда есть блокировка аккаунта после нескольких неудачных попыток, а тестовый аккаунт общий
- Баг-репорты заведены по версии https://with-bugs.practicesoftwaretesting.com, автотесты гоняются на рабочей версии
