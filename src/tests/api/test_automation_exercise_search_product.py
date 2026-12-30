"""API-12–19. Поиск товаров."""

import allure
import pytest

from src.data.urls import SEARCH_PRODUCT

pytestmark = [
    allure.epic("Automation Exercise"),
    allure.feature("API поиска"),
    pytest.mark.regression,
]


@allure.step("Поиск по запросу «{query}»")
def search(api_client, query):
    """Возвращает выдачу после проверки HTTP и кода API."""
    response = api_client.request(
        "POST", SEARCH_PRODUCT, {"search_product": query}
    )
    assert response.status_code == 200
    body = response.json()
    assert body["responseCode"] == 200
    assert isinstance(body["products"], list)
    return body["products"]


@pytest.mark.smoke
@allure.title("API-12. Поиск Blue Top по полному названию")
def test_exact_name(api_client):
    """Проверяет единственное совпадение по полному названию."""
    items = search(api_client, "Blue Top")
    with allure.step("Проверить единственное совпадение по id и названию"):
        assert [(p["id"], p["name"]) for p in items] == [(1, "Blue Top")]


@allure.title("API-13. Регистр запроса не влияет на выдачу")
def test_case_insensitive_search(api_client):
    """Сравнивает ID товаров при изменении регистра запроса."""
    original = search(api_client, "Blue Top")
    upper = search(api_client, "BLUE TOP")
    with allure.step("Сравнить идентификаторы без учёта порядка"):
        assert original and upper
        assert sorted(p["id"] for p in original) == sorted(
            p["id"] for p in upper
        )


@allure.title("API-14. Поиск по части слова jean")
def test_partial_name(api_client):
    """Проверяет поиск нескольких товаров по части названия."""
    items = search(api_client, "jean")
    with allure.step("Проверить все названия и наличие Soft Stretch Jeans"):
        names = [p["name"] for p in items]
        assert len(names) > 1
        assert "Soft Stretch Jeans" in names
        for name in names:
            assert "jean" in name.lower(), name


@allure.title("API-15. Поиск tshirt находит товары по категории")
def test_search_by_category(api_client):
    """Проверяет поиск по категории при дефисе в названии."""
    items = search(api_client, "tshirt")
    with allure.step(
        "Проверить два товара и категорию футболки с дефисом в названии"
    ):
        categories = {p["name"]: p["category"]["category"] for p in items}
        assert "Men Tshirt" in categories
        assert categories["Pure Cotton V-Neck T-Shirt"] == "Tshirts"


@allure.title("API-16. Поиск top возвращает разные товары без дублей")
def test_multiple_results(api_client):
    """Проверяет выдачу по запросу top на дубликаты."""
    items = search(api_client, "top")
    with allure.step("Проверить контрольные позиции и уникальность id"):
        assert {"Blue Top", "Winter Top"} <= {p["name"] for p in items}
        assert len({p["id"] for p in items}) == len(items)


@allure.title("API-17. Данные Men Tshirt в поиске совпадают с каталогом")
def test_search_matches_catalog(api_client, products):
    """Сверяет поля найденного товара с каталогом."""
    items = search(api_client, "Men Tshirt")
    with allure.step(
        "Сверить название, цену, бренд и категорию товара с id 2"
    ):
        expected = [p for p in products if p["id"] == 2]
        actual = [p for p in items if p["id"] == 2]
        assert len(expected) == len(actual) == 1
        for field in ("name", "price", "brand", "category"):
            assert actual[0][field] == expected[0][field], field


@allure.title("API-18. Несуществующий товар даёт пустую выдачу")
def test_no_results(api_client):
    """Проверяет пустую выдачу для неизвестного товара."""
    items = search(api_client, "otus_missing_9741")
    with allure.step("Проверить пустой список товаров"):
        assert items == []


@allure.title(
    "API-19. При смене запроса результаты предыдущего поиска исчезают"
)
def test_change_query(api_client):
    """Проверяет смену выдачи при повторном поиске."""
    first = search(api_client, "Blue Top")
    second = search(api_client, "Men Tshirt")
    with allure.step(
        "Проверить, что во второй выдаче есть Men Tshirt и нет Blue Top"
    ):
        assert 1 in {p["id"] for p in first}
        ids = {p["id"] for p in second}
        assert 2 in ids
        assert 1 not in ids
