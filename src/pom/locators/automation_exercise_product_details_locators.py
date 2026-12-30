"""Локаторы карточки товара."""

from selenium.webdriver.common.by import By


class ProductDetailsLocators:
    """Поля и кнопки карточки товара."""

    NAME = (By.CSS_SELECTOR, ".product-information h2")
    PRICE = (By.CSS_SELECTOR, ".product-information span > span")
    CATEGORY = (By.CSS_SELECTOR, ".product-information p:first-of-type")
    QUANTITY = (By.ID, "quantity")
    BRAND = (By.XPATH, "//div[@class='product-information']/p[b='Brand:']")
    CONDITION = (
        By.XPATH,
        "//div[@class='product-information']/p[b='Condition:']",
    )
    AVAILABILITY = (
        By.XPATH,
        "//div[@class='product-information']/p[b='Availability:']",
    )
    ADD = (By.CSS_SELECTOR, ".product-information button.cart")
