# BR-04. Форма Contact принимает email без домена (`test@`)

| | |
|---|---|
| **Серьёзность** | Major |
| **Приоритет** | Medium |
| **Стенд** | https://with-bugs.practicesoftwaretesting.com (Toolshop v5.0 with bugs) |
| **Окружение** | Windows 11, Google Chrome 159.0.8154.110 (64 бит) |
| **Компонент** | Форма обратной связи `#/contact` |
| **Дата** | 20.12.2026 |

## Предусловия

Пользователь не авторизован

## Шаги воспроизведения

1. Открыть `#/contact`
2. В поле "Email address" ввести `test@`
3. Остальные поля не заполнять, нажать "Send"

## Фактический результат

Под пустыми полями появились ошибки (First name, Last name, Subject, Message), а под полем Email ошибки нет - значение `test@` считается корректным

## Ожидаемый результат

Под полем Email ошибка "Email format is invalid" - так работает рабочая версия сайта (practicesoftwaretesting.com/contact) с тем же вводом

## Данные из DevTools

**Elements:** После нажатия "Send" в DOM есть элементы ошибок для других полей, а элемента `data-test="email-error"` нет:

```html
<div data-test="first-name-error">First name is required</div>
<div data-test="last-name-error">Last name is required</div>
<!-- email-error отсутствует, хотя в поле "test@" -->
<div data-test="subject-error">Subject is required</div>
<div data-test="message-error">Message is required</div>
```

**Console:** Ошибок нет

**Network:** Запрос на отправку не уходит (форма не прошла проверку по другим полям), поэтому проверить, отсеет ли такой email бэкенд, из этого сценария нельзя

## Локализация

Фронтенд: проверка формата email отключена или срабатывает только на пустое значение. Стоит отдельно проверить, принимает ли такой email API - если да, это вторая проблема, уже на бэкенде

## Вложения

![Нет ошибки под полем Email](img/br-04-email-validation.jpg)
