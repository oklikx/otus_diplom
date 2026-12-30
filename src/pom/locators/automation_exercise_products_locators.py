"""Локаторы каталога, поиска и фильтров."""

from selenium.webdriver.common.by import By


class ProductsLocators:
    """Элементы выдачи товаров, поиска и категорий."""

    TITLE = (By.CSS_SELECTOR, ".features_items h2.title")
    NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    SEARCH = (By.ID, "search_product")
    SUBMIT = (By.ID, "submit_search")
    WOMEN = (By.CSS_SELECTOR, "a[href='#Women']")
    TOPS = (By.XPATH, "//div[@id='Women']//a[normalize-space()='Tops']")

    @staticmethod
    def price(product_id):
        """Возвращает локатор цены товара по ID."""
        return (
            By.CSS_SELECTOR,
            ".features_items .productinfo:has("
            f"[data-product-id='{product_id}']) h2",
        )

    @staticmethod
    def details(product_id):
        """Возвращает локатор ссылки на карточку товара."""
        return (
            By.CSS_SELECTOR,
            f".features_items a[href='/product_details/{product_id}']",
        )

    @staticmethod
    def add(product_id):
        """Находит кнопку на панели, появляющейся при наведении."""
        return (
            By.CSS_SELECTOR,
            ".features_items .product-overlay a.add-to-cart"
            f"[data-product-id='{product_id}']",
        )
