"""API-08–11. Справочник брендов."""

import allure
import pytest

from src.data.urls import BRANDS_LIST

pytestmark = [
    allure.epic("Automation Exercise"),
    allure.feature("API брендов"),
    pytest.mark.regression,
]


@pytest.fixture
def brands(api_client):
    """Получает справочник брендов и проверяет коды ответа."""
    response = api_client.request("GET", BRANDS_LIST)
    with allure.step("Проверить HTTP-статус, код API и наличие брендов"):
        assert response.status_code == 200
        body = response.json()
        assert body["responseCode"] == 200
        items = body["brands"]
        assert isinstance(items, list) and items, (
            "Ожидался непустой справочник"
        )
        return items


@pytest.mark.smoke
@allure.title("API-08. Справочник брендов содержит список объектов")
def test_brands_list(brands):
    """Проверяет, что каждая запись бренда является объектом."""
    with allure.step("Проверить тип каждой записи"):
        for item in brands:
            assert isinstance(item, dict), item


@allure.title(
    "API-09. Идентификаторы записей брендов положительные и уникальные"
)
def test_brand_ids(brands):
    """Проверяет уникальность и положительные значения ID."""
    with allure.step("Проверить тип, значение и уникальность id"):
        ids = [item["id"] for item in brands]
        for brand_id in ids:
            assert type(brand_id) is int and brand_id > 0, brand_id
        assert len(ids) == len(set(ids)), ids


@allure.title("API-10. Названия заполнены, Polo и H&M есть в справочнике")
def test_brand_names(brands):
    """Проверяет заполненность названий и наличие Polo и H&M."""
    with allure.step("Проверить названия и наличие двух контрольных брендов"):
        names = [item["brand"] for item in brands]
        for name in names:
            assert isinstance(name, str) and name.strip(), name
        assert {"Polo", "H&M"} <= set(names)


@allure.title("API-11. Все бренды товаров есть в справочнике")
def test_catalog_brands(brands, products):
    """Сверяет бренды всех товаров со справочником."""
    with allure.step("Найти бренды каталога, отсутствующие в справочнике"):
        missing = {p["brand"] for p in products} - {b["brand"] for b in brands}
        assert not missing, f"Отсутствуют бренды: {missing}"
