"""Локаторы ссылок в шапке магазина."""

from selenium.webdriver.common.by import By


class HeaderLocators:
    """Элементы навигации в шапке страницы."""

    PRODUCTS = (By.CSS_SELECTOR, "header a[href='/products']")
    CART = (By.CSS_SELECTOR, "header a[href='/view_cart']")
