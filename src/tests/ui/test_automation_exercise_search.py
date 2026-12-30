"""UI-03 и UI-04. Поиск товаров на витрине."""

import allure
import pytest

from src.pom.pages.product_details_page import ProductDetailsPage

pytestmark = [
    allure.epic("Automation Exercise"),
    allure.feature("UI поиска"),
    pytest.mark.regression,
]


@allure.title("UI-03. Поиск Blue Top по полному названию")
def test_search_product(catalog, driver, base_url):
    """Открывает карточку единственного результата поиска."""
    catalog.search("Blue Top")
    with allure.step("Проверить единственное совпадение"):
        assert catalog.title() == "searched products"
        assert catalog.names() == ["Blue Top"]
    catalog.open_details(1)
    with allure.step("Проверить название в открытой карточке"):
        assert ProductDetailsPage(driver, base_url).name() == "Blue Top"


@allure.title("UI-04. Поиск отсутствующего товара")
def test_search_empty(catalog):
    """Проверяет пустую выдачу и доступность нового поиска."""
    with allure.step("Убедиться, что до поиска товары есть"):
        assert catalog.names()
    catalog.search("otus_missing_9741")
    with allure.step(
        "Проверить пустую выдачу и доступность повторного поиска"
    ):
        assert catalog.title() == "searched products"
        assert catalog.names() == []
        assert catalog.can_search()
