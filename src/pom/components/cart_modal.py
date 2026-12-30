"""Действия в окне подтверждения добавления товара."""

import allure

from src.pom.locators.automation_exercise_cart_locators import (
    CartLocators as L,
)
from src.pom.pages.base_page import BasePage


class CartModal(BasePage):
    """Окно выбора действия после добавления товара."""

    @allure.step("Открыть корзину через View Cart")
    def view_cart(self):
        """Переходит из окна подтверждения в корзину."""
        self.click(L.VIEW)

    @allure.step("Продолжить покупки")
    def continue_shopping(self):
        """Закрывает окно и ждёт возвращения к покупкам."""
        self.click(L.CONTINUE)
        self.wait_until_hidden(L.CONTINUE)
