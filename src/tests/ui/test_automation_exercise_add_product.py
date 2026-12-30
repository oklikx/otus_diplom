"""UI-06–09. Добавление товаров и сохранение корзины."""

import allure
import pytest

from src.pom.pages.cart_page import CartPage
from src.pom.pages.product_details_page import ProductDetailsPage

pytestmark = [
    allure.epic("Automation Exercise"),
    allure.feature("UI корзины"),
    pytest.mark.regression,
]


def expected_item(name, price, quantity):
    """Вычисляет ожидаемую сумму строки по цене из каталога."""
    unit_price = int(price.removeprefix("Rs. "))
    return {
        "name": name,
        "price": price,
        "quantity": quantity,
        "total": f"Rs. {unit_price * quantity}",
    }


@pytest.mark.smoke
@allure.title("UI-06. Добавление Blue Top из каталога")
def test_add_from_catalog(catalog, driver, base_url):
    """Сверяет единственную позицию с товаром из каталога."""
    price = catalog.price(1)
    catalog.add_to_cart(1).view_cart()
    cart = CartPage(driver, base_url)
    with allure.step("Сверить единственную позицию с ценой каталога"):
        assert cart.items() == [expected_item("Blue Top", price, 1)]


@allure.title("UI-07. Сумма за три единицы Blue Top")
def test_add_three_items(catalog, driver, base_url):
    """Проверяет стоимость трёх единиц Blue Top в одной строке."""
    price = catalog.price(1)
    catalog.open_details(1)
    ProductDetailsPage(driver, base_url).add_to_cart(3).view_cart()
    cart = CartPage(driver, base_url)
    with allure.step(
        "Проверить количество и тройную стоимость в одной строке"
    ):
        assert cart.items() == [expected_item("Blue Top", price, 3)]


@allure.title("UI-08. Два разных товара в корзине")
def test_two_products(catalog, driver, base_url):
    """Сверяет две позиции независимо от порядка строк."""
    expected = [
        expected_item("Blue Top", catalog.price(1), 1),
        expected_item("Men Tshirt", catalog.price(2), 1),
    ]
    catalog.add_to_cart(1).continue_shopping()
    catalog.add_to_cart(2).view_cart()
    cart = CartPage(driver, base_url)
    with allure.step("Сверить обе позиции независимо от порядка строк"):
        assert sorted(cart.items(), key=lambda item: item["name"]) == expected


@allure.title("UI-09. Корзина сохраняется после обновления страницы")
def test_refresh_cart(catalog, driver, base_url):
    """Сравнивает корзину до и после обновления страницы."""
    price = catalog.price(2)
    catalog.open_details(2)
    ProductDetailsPage(driver, base_url).add_to_cart(2).view_cart()
    cart = CartPage(driver, base_url)
    before = cart.items()
    assert before == [expected_item("Men Tshirt", price, 2)]
    cart.refresh()
    with allure.step("Сравнить корзину до и после обновления"):
        assert cart.items() == before
