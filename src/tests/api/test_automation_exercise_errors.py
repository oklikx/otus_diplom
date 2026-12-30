"""API-20–22. Документированные ошибки API магазина."""

import allure
import pytest

from src.data.urls import BRANDS_LIST, PRODUCTS_LIST, SEARCH_PRODUCT

pytestmark = [
    allure.epic("Automation Exercise"),
    allure.feature("Ошибки API"),
    pytest.mark.regression,
]


@allure.title("API-20. Поиск без обязательного поля search_product")
def test_missing_search_parameter(api_client):
    """Проверяет ошибку поиска без обязательного поля."""
    response = api_client.request("POST", SEARCH_PRODUCT)
    with allure.step(
        "Проверить HTTP 200, код API 400 и сообщение о пропущенном поле"
    ):
        assert response.status_code == 200
        body = response.json()
        assert body["responseCode"] == 400
        assert (
            body["message"] == "Bad request, search_product parameter "
            "is missing in POST request."
        )


@allure.title("{case_id}. Метод {method} не поддерживается для {path}")
@pytest.mark.parametrize(
    "case_id, method, path",
    [
        ("API-21", "POST", PRODUCTS_LIST),
        ("API-22", "PUT", BRANDS_LIST),
    ],
)
def test_unsupported_method(api_client, case_id, method, path):
    """Сверяет код и сообщение о недопустимом методе."""
    response = api_client.request(method, path)
    with allure.step("Проверить HTTP 200, код API 405 и сообщение об ошибке"):
        assert response.status_code == 200
        body = response.json()
        assert body["responseCode"] == 405
        assert body["message"] == "This request method is not supported."
