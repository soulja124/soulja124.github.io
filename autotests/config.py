import os

API_URL = os.getenv("API_URL", "https://api.practicesoftwaretesting.com")

# Тестовый пользователь из документации стенда
USER_EMAIL = os.getenv("USER_EMAIL", "customer@practicesoftwaretesting.com")
USER_PASSWORD = os.getenv("USER_PASSWORD", "welcome01")

# Для негативных проверок входа берём несуществующий email,
# чтобы не заблокировать общий тестовый аккаунт неудачными попытками
UNKNOWN_EMAIL = "nobody.qa.portfolio@example.com"
