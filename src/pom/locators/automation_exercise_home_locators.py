"""Локаторы главной страницы."""

from selenium.webdriver.common.by import By


class HomeLocators:
    """Признаки загрузки главной страницы."""

    SLIDER = (By.ID, "slider")
