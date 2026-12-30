"""UI-01, UI-02 и UI-05. Каталог, карточка товара и категории."""

import allure
import pytest

from src.pom.pages.product_details_page import ProductDetailsPage

pytestmark = [
    allure.epic("Automation Exercise"),
    allure.feature("UI каталога"),
    pytest.mark.regression,
]


@pytest.mark.smoke
@allure.title("UI-01. Переход в каталог через главное меню")
def test_catalog(catalog):
    """Проверяет доступность цен и ссылок для двух товаров."""
    with allure.step(
        "Проверить заголовок, названия, цены и ссылки двух товаров"
    ):
        assert catalog.title() == "all products"
        names = catalog.names()
        for product_id, name in [(1, "Blue Top"), (2, "Men Tshirt")]:
            assert name in names
            assert catalog.price(product_id).startswith("Rs. ")
            assert catalog.details_link(product_id).text == "View Product"


@allure.title("UI-02. Карточка Blue Top соответствует каталогу")
def test_product_details(catalog, driver, base_url):
    """Сверяет цену и характеристики Blue Top в карточке."""
    price = catalog.price(1)
    catalog.open_details(1)
    details = ProductDetailsPage(driver, base_url)
    with allure.step(
        "Сверить название, цену, категорию, бренд, наличие и количество"
    ):
        assert details.name() == "Blue Top"
        assert details.price() == price
        assert details.category() == "Women > Tops"
        assert details.brand() == "Polo"
        assert details.availability()
        assert details.condition()
        assert details.quantity() == 1


@allure.title("UI-05. Фильтрация каталога по категории Women → Tops")
def test_women_tops(catalog, driver, base_url):
    """Проверяет выдачу и карточку в категории Women > Tops."""
    catalog.open_women_tops()
    with allure.step("Проверить заголовок и состав категории"):
        assert catalog.title() == "women - tops products"
        names = catalog.names()
        assert "Blue Top" in names
        assert "Men Tshirt" not in names
    catalog.open_details(1)
    with allure.step("Сверить категорию в карточке"):
        details = ProductDetailsPage(driver, base_url)
        assert details.name() == "Blue Top"
        assert details.category() == "Women > Tops"
