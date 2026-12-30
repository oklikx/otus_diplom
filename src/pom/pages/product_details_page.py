"""Характеристики товара и выбор количества."""

import allure

from src.pom.components.cart_modal import CartModal
from src.pom.locators.automation_exercise_product_details_locators import (
    ProductDetailsLocators as L,
)
from src.pom.pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    """Карточка выбранного товара."""

    def name(self):
        """Возвращает название товара."""
        return self.visible(L.NAME).text

    def category(self):
        """Читает категорию без подписи поля."""
        return self.visible(L.CATEGORY).text.removeprefix("Category: ").strip()

    def price(self):
        """Возвращает отображаемую цену с обозначением валюты."""
        return self.visible(L.PRICE).text

    def brand(self):
        """Возвращает бренд без подписи поля."""
        return self.visible(L.BRAND).text.removeprefix("Brand: ").strip()

    def availability(self):
        """Читает статус наличия товара."""
        return (
            self.visible(L.AVAILABILITY)
            .text.removeprefix("Availability:")
            .strip()
        )

    def condition(self):
        """Читает состояние товара."""
        return (
            self.visible(L.CONDITION).text.removeprefix("Condition:").strip()
        )

    def quantity(self):
        """Возвращает количество из поля ввода как целое число."""
        return int(self.visible(L.QUANTITY).get_property("value"))

    @allure.step("Добавить товар из карточки в количестве {quantity}")
    def add_to_cart(self, quantity):
        """Задаёт количество и добавляет товар из карточки."""
        self.fill(L.QUANTITY, quantity)
        self.click(L.ADD)
        return CartModal(self.driver, self.base_url)
