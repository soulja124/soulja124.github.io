# Чек-лист: REST API

База: `https://api.practicesoftwaretesting.com`

Документация: https://api.practicesoftwaretesting.com/api/documentation (Swagger)

## Товары

| № | Запрос | Проверка | Приоритет |
|---|--------|----------|-----------|
| 1 | `GET /products` | Статус 200. В ответе поля пагинации `current_page`, `per_page`, `total`, `last_page` и массив `data`. Товаров в `data` не больше, чем `per_page` | High |
| 2 | `GET /products?page=2` | Статус 200, `current_page` = 2. Товары не повторяют товары с 1-й страницы | Medium |
| 3 | `GET /products?page=999` | Статус 200, `data` - пустой массив, сервер не падает с 500 | Low |
| 4 | `GET /products/{id}` | Статус 200. Есть `id` (совпадает с запрошенным), `name`, `description`, `price` больше 0, объекты `category` и `brand` | High |
| 5 | `GET /products/{несуществующий id}` | Статус 404, тело `{"message": "Requested item not found"}`, без стектрейса и внутренних данных | High |
| 6 | `GET /products?sort=name,asc` | Статус 200, названия в `data` по алфавиту от A к Z | Medium |
| 7 | `GET /products?sort=price,desc` | Статус 200, цены в `data` по убыванию | Medium |
| 8 | `GET /products/search?q=pliers` | Статус 200, `data` не пустой, в `name` каждого товара есть "pliers" без учёта регистра | High |
| 9 | `GET /products/search?q=` | Пустой запрос не приводит к 500: либо 200 со всеми товарами, либо 4xx с понятной ошибкой | Low |
| 10 | `GET /brands`, `GET /categories` | Статус 200, ответ - массив, у каждого элемента есть `id` и `name`, у категорий ещё `slug` | Medium |

## Авторизация

| № | Запрос | Проверка | Приоритет |
|---|--------|----------|-----------|
| 11 | `POST /users/login` с верными email и паролем | Статус 200. В ответе `access_token` (непустая строка), `token_type` = `bearer`, `expires_in` больше 0 | High |
| 12 | `POST /users/login` с неверным паролем или несуществующим email | Статус 401, токена в ответе нет. Сообщение одинаковое в обоих случаях, по нему нельзя понять, существует ли email | High |
| 13 | `POST /users/login` без тела или с пустыми полями | Статус из группы 4xx с описанием ошибки валидации, не 500 | Medium |
| 14 | `GET /users/me` с токеном из п. 11 | Статус 200, `email` совпадает с тем, под которым вошли. Пароля и его хеша в ответе нет | High |
| 15 | `GET /users/me` без заголовка `Authorization` | Статус 401, данных пользователя в ответе нет | High |
| 16 | `GET /users/me` с испорченным токеном (`Bearer abc`) | Статус 401, данных пользователя в ответе нет | Medium |
| 17 | `GET /users/logout` с токеном, затем `GET /users/me` с тем же токеном | Выход выполнен успешно, после него запрос со старым токеном возвращает 401 | Medium |

## Корзина

| № | Запрос | Проверка | Приоритет |
|---|--------|----------|-----------|
| 18 | `POST /carts` | Статус 201, в ответе `id` новой корзины | High |
| 19 | `POST /carts/{id}` с `product_id` товара в наличии и `quantity` = 2 | Статус 200, тело `{"result": "item added or updated"}` | High |
| 20 | `GET /carts/{id}` после п. 19 | Статус 200, в `cart_items` добавленный товар: `product_id` совпадает, `quantity` = 2 | High |
| 21 | `PUT /carts/{id}/product/quantity` с новым количеством | Статус 200, при повторном `GET /carts/{id}` количество обновлено | Medium |
| 22 | `DELETE /carts/{id}/product/{productId}` | Товар удалён: в `GET /carts/{id}` его больше нет | Medium |
| 23 | `POST /carts/{id}` с `quantity` = 0 или -1 | Статус 422 (ошибка валидации), товар в корзину не попал | Medium |
| 24 | `POST /carts/{id}` с несуществующим `product_id` | Статус из группы 4xx с понятной ошибкой, не 500, корзина не изменилась | Medium |
| 25 | `GET /carts/{несуществующий id}` | Статус 404, не 500 | Low |

## Общее

| № | Проверка | Приоритет |
|---|----------|-----------|
| 26 | Во всех ответах заголовок `Content-Type: application/json`, тело - корректный JSON | Low |
| 27 | Время ответа `GET /products` меньше 2 секунд | Low |
| 28 | Неподдерживаемый метод (например, `DELETE /products`) возвращает 405, а не 500 | Low |
| 29 | Ответы с ошибками не содержат стектрейс, SQL-запросы и пути к файлам на сервере | Medium |
