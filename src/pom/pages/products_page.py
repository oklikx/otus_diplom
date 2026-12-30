"""Просмотр каталога, фильтрация и поиск товаров."""

import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC

from src.pom.components.cart_modal import CartModal
from src.pom.locators.automation_exercise_products_locators import (
    ProductsLocators as L,
)
from src.pom.pages.base_page import BasePage


class ProductsPage(BasePage):
    """Каталог товаров, включая выдачу поиска и фильтров."""

    def title(self):
        """Возвращает заголовок выдачи в нижнем регистре."""
        return self.visible(L.TITLE).text.strip().lower()

    def names(self):
        """Возвращает названия товаров без блока рекомендаций."""
        self.visible(L.TITLE)
        return [item.text for item in self.driver.find_elements(*L.NAMES)]

    def price(self, product_id):
        """Читает цену товара по его ID в каталоге."""
        return self.visible(L.price(product_id)).text

    def details_link(self, product_id):
        """Возвращает видимую ссылку на карточку товара."""
        return self.visible(L.details(product_id))

    @allure.step("Открыть карточку товара с ID {product_id}")
    def open_details(self, product_id):
        """Переходит в карточку товара по ID."""
        self.click(L.details(product_id))

    @allure.step("Найти товар по запросу «{query}»")
    def search(self, query):
        """Отправляет запрос и ждёт обновления страницы."""
        title = self.visible(L.TITLE)
        self.fill(L.SEARCH, query)
        self.click(L.SUBMIT)
        self.wait.until(EC.staleness_of(title))

    def can_search(self):
        """Проверяет доступность поля для нового запроса."""
        return self.visible(L.SEARCH).is_enabled()

    @allure.step("Выбрать Women → Tops")
    def open_women_tops(self):
        """Выбирает подкатегорию Tops в разделе Women."""
        self.click(L.WOMEN)
        self.click(L.TOPS)

    @allure.step("Добавить из каталога товар с ID {product_id}")
    def add_to_cart(self, product_id):
        # При наведении магазин перекрывает исходную кнопку панелью товара.
        """Добавляет товар из каталога и возвращает окно выбора."""
        price = self.visible(L.price(product_id))
        ActionChains(self.driver).move_to_element(price).perform()
        self.click(L.add(product_id))
        return CartModal(self.driver, self.base_url)
