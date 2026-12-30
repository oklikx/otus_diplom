"""Общие действия для страниц магазина."""

import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.logger_config import setup_logger


class BasePage:
    """Общие действия и явные ожидания Selenium."""

    def __init__(self, driver: WebDriver, base_url: str, timeout=15):
        """Связывает страницу с браузером и задаёт время ожидания."""
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)
        self.logger = setup_logger()

    @allure.step("Открыть страницу {path}")
    def open(self, path="/"):
        """Открывает путь относительно базового адреса."""
        self.logger.info("Открываем страницу %s", path)
        self.driver.get(f"{self.base_url}/{path.lstrip('/')}")

    def visible(self, locator):
        """Ждёт видимости элемента и возвращает его."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        """Дожидается готовности элемента и нажимает на него."""
        self.logger.info("Нажимаем на элемент %s", locator)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        """Очищает поле и вводит новое значение."""
        self.logger.info("Заполняем поле %s", locator)
        field = self.visible(locator)
        field.clear()
        field.send_keys(str(value))

    def wait_until_hidden(self, locator):
        """Ждёт скрытия элемента или его удаления из DOM."""
        self.wait.until(EC.invisibility_of_element_located(locator))
