"""Локаторы корзины и окна подтверждения."""

from selenium.webdriver.common.by import By


class CartLocators:
    """Элементы строк корзины и подтверждения покупки."""

    VIEW = (By.CSS_SELECTOR, "#cartModal a[href='/view_cart']")
    CONTINUE = (By.CSS_SELECTOR, "#cartModal .close-modal")
    ROWS = (By.CSS_SELECTOR, "#cart_info_table tbody tr[id^='product-']")
    NAME = (By.CSS_SELECTOR, ".cart_description h4 a")
    PRICE = (By.CSS_SELECTOR, ".cart_price p")
    QUANTITY = (By.CSS_SELECTOR, ".cart_quantity button")
    TOTAL = (By.CSS_SELECTOR, ".cart_total_price")
    EMPTY = (By.ID, "empty_cart")

    @staticmethod
    def remove(product_id):
        """Возвращает локатор удаления товара с заданным ID."""
        return By.CSS_SELECTOR, f"#product-{product_id} .cart_quantity_delete"
