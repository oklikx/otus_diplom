"""UI-10. Удаление последнего товара."""

import allure
import pytest

from src.pom.components.header import Header
from src.pom.pages.cart_page import CartPage


@pytest.mark.regression
@allure.epic("Automation Exercise")
@allure.feature("UI корзины")
@allure.title(
    "UI-10. После удаления последнего товара корзина остаётся пустой"
)
def test_remove_last_product(catalog, driver, base_url):
    """Проверяет пустую корзину после удаления и нового входа."""
    catalog.add_to_cart(1).view_cart()
    cart = CartPage(driver, base_url)
    with allure.step("Убедиться, что в корзине только Blue Top"):
        assert [item["name"] for item in cart.items()] == ["Blue Top"]
    cart.remove(1)
    assert cart.is_empty()
    Header(driver, base_url).open_cart()
    assert cart.is_empty()
