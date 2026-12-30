"""Навигация по разделам магазина."""

import allure

from src.pom.locators.automation_exercise_header_locators import HeaderLocators
from src.pom.pages.base_page import BasePage


class Header(BasePage):
    """Ссылки главного меню магазина."""

    @allure.step("Перейти в каталог через Products")
    def open_products(self):
        """Открывает каталог из шапки сайта."""
        self.click(HeaderLocators.PRODUCTS)

    @allure.step("Вернуться в корзину через меню Cart")
    def open_cart(self):
        """Переходит в корзину через главное меню."""
        self.click(HeaderLocators.CART)
