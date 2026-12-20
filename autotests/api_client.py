import requests

from config import API_URL


class ApiClient:
    def __init__(self, base_url=API_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def get(self, path, **kwargs):
        return self.session.get(self.base_url + path, timeout=15, **kwargs)

    def post(self, path, **kwargs):
        return self.session.post(self.base_url + path, timeout=15, **kwargs)

    def login(self, email, password):
        return self.post("/users/login", json={"email": email, "password": password})

    def in_stock_product(self):
        """Первый товар, который есть в наличии и не сдаётся в аренду.

        Стенд общий: остатки меняются, и конкретный товар может закончиться,
        поэтому не привязываемся к одному названию
        """
        page = 1
        while True:
            resp = self.get("/products", params={"page": page})
            resp.raise_for_status()
            body = resp.json()
            for product in body["data"]:
                if product["in_stock"] and not product["is_rental"]:
                    return product
            if page >= body["last_page"]:
                raise AssertionError("На стенде нет ни одного товара в наличии")
            page += 1
