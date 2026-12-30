"""Переход с главной страницы в каталог."""

import allure

from src.pom.components.header import Header
from src.pom.locators.automation_exercise_home_locators import HomeLocators
from src.pom.pages.base_page import BasePage


class HomePage(BasePage):
    """Главная страница интернет-магазина."""

    @allure.step("Открыть главную страницу и перейти в каталог")
    def open_catalog(self):
        """Ждёт загрузки главной страницы и открывает каталог."""
        self.open()
        self.visible(HomeLocators.SLIDER)
        Header(self.driver, self.base_url).open_products()
