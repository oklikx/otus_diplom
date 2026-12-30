"""Просмотр и изменение содержимого корзины."""

import allure

from src.pom.locators.automation_exercise_cart_locators import (
    CartLocators as L,
)
from src.pom.pages.base_page import BasePage


class CartPage(BasePage):
    """Корзина текущей браузерной сессии."""

    @allure.step("Прочитать название, цену, количество и сумму каждой позиции")
    def items(self):
        """Возвращает данные строк корзины в порядке отображения."""
        self.visible(L.ROWS)
        return [
            {
                "name": row.find_element(*L.NAME).text,
                "price": row.find_element(*L.PRICE).text,
                "quantity": int(row.find_element(*L.QUANTITY).text),
                "total": row.find_element(*L.TOTAL).text,
            }
            for row in self.driver.find_elements(*L.ROWS)
        ]

    @allure.step("Обновить страницу корзины")
    def refresh(self):
        """Обновляет страницу с сохранением текущей сессии."""
        self.driver.refresh()

    @allure.step("Удалить товар с ID {product_id}")
    def remove(self, product_id):
        """Удаляет товар по ID и ждёт исчезновения кнопки."""
        self.click(L.remove(product_id))
        self.wait_until_hidden(L.remove(product_id))

    @allure.step("Проверить состояние пустой корзины")
    def is_empty(self):
        """Проверяет сообщение о пустой корзине и отсутствие строк."""
        message = self.visible(L.EMPTY).text
        return "Cart is empty!" in message and not self.driver.find_elements(
            *L.ROWS
        )
