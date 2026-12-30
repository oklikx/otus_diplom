"""HTTP-клиент для публичного API магазина."""

import allure
import requests


class ApiClient:
    """Клиент публичного API с вложениями ответов в Allure."""

    def __init__(self, base_url: str):
        """Сохраняет базовый адрес для запросов к магазину."""
        self.base_url = base_url.rstrip("/")

    @allure.step("{method} {path}")
    def request(
        self, method: str, path: str, data: dict | None = None
    ) -> requests.Response:
        """Отправляет запрос и прикладывает ответ к отчёту Allure."""
        response = requests.request(
            method, self.base_url + path, data=data, timeout=20
        )
        allure.attach(
            response.content,
            name=f"Ответ API (HTTP {response.status_code})",
            attachment_type=allure.attachment_type.JSON,
        )
        return response
