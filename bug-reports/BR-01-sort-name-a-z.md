# BR-01. Сортировка "Name (A - Z)" выводит товары в обратном порядке (от Z к A)

| | |
|---|---|
| **Серьёзность** | Major |
| **Приоритет** | High |
| **Стенд** | https://with-bugs.practicesoftwaretesting.com (Toolshop v5.0 with bugs) |
| **Окружение** | Windows 11, Google Chrome 159.0.8154.110 (64 бит) |
| **Компонент** | Каталог, сортировка |
| **Дата** | 20.12.2026 |

## Предусловия

Пользователь не авторизован, фильтры и поиск не применены

## Шаги воспроизведения

1. Открыть главную страницу
2. В блоке "Sorth" выбрать "Name (A - Z)"

## Фактический результат

Товары выводятся от Z к A: Wood Saw, Thor Hammer, Slip Joint Pliers, Sledgehammer, Sheet Sander, Random Orbit Sander, Pliers, Phillips Screwdriver, Open-end Spanners (Set)

## Ожидаемый результат

Товары выводятся по алфавиту от A к Z

## Данные из DevTools

**Network:** После выбора "Name (A - Z)" фронт отправляет:

```
GET https://api-with-bugs.practicesoftwaretesting.com/products?sort=name,desc&between=price,1&page=0
Status: 200
```

То есть в API уходит `sort=name,desc`, хотя пользователь выбрал сортировку по возрастанию

**Elements:** У пунктов списка перепутаны значения:

```html
<option value="name,desc">Name (A - Z)</option>
<option value="name,asc">Name (Z - A)</option>
<option value="price,asc">Price (High - Low)</option>
<option value="price,desc">Price (Low - High)</option>
```

На рабочей версии (practicesoftwaretesting.com) у "Name (A - Z)" значение `name,asc`

**Console:** Ошибок, связанных с сортировкой, нет

## Локализация

Дефект на фронтенде: API отдаёт данные строго по переданному параметру, а неверный параметр формирует выпадающий список. Та же проблема у сортировки по цене - "High - Low" и "Low - High" тоже перепутаны (можно завести отдельным дефектом или исправить вместе)

## Вложения

![Сортировка A - Z](img/br-01-sort-a-z.jpg)
