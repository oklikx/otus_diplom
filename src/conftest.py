"""Общие параметры и фикстуры тестов."""

import allure
import pytest
from selenium import webdriver

from src.data.urls import BASE_URL, PRODUCTS_LIST
from src.helpers.api_client import ApiClient
from src.logger_config import setup_logger
from src.pom.pages.home_page import HomePage
from src.pom.pages.products_page import ProductsPage

DRIVER_KEY = pytest.StashKey[webdriver.Remote]()


def pytest_addoption(parser):
    """Регистрирует параметры адреса магазина и запуска браузера."""
    parser.addoption("--url", default=BASE_URL, help="Базовый адрес магазина")
    ui = parser.getgroup("selenium")
    ui.addoption("--browser", choices=["chrome", "firefox"], default="chrome")
    ui.addoption("--executor", choices=["local", "selenoid"], default="local")
    ui.addoption(
        "--headless", action="store_true", help="Запуск без окна браузера"
    )
    ui.addoption("--selenoid-url", default="http://localhost:4444/wd/hub")
    ui.addoption("--browser-version", help="Версия браузера в Selenoid")


@pytest.fixture(scope="session")
def base_url(request):
    """Возвращает адрес магазина без завершающего слеша."""
    return request.config.getoption("--url").rstrip("/")


@pytest.fixture(scope="session")
def api_client(base_url):
    """Создаёт общий HTTP-клиент для текущей сессии pytest."""
    return ApiClient(base_url)


@pytest.fixture
def products(api_client):
    """Получает непустой каталог и проверяет оба кода ответа."""
    response = api_client.request("GET", PRODUCTS_LIST)
    with allure.step("Проверить HTTP-статус, код API и наличие товаров"):
        assert response.status_code == 200
        body = response.json()
        assert body["responseCode"] == 200
        items = body["products"]
        assert isinstance(items, list) and items, (
            "Ожидался непустой список товаров"
        )
        return items


@pytest.fixture
def driver(request):
    """Отдельная браузерная сессия для каждого UI-теста."""
    config = request.config
    browser = config.getoption("--browser")
    executor = config.getoption("--executor")
    options = (
        webdriver.ChromeOptions()
        if browser == "chrome"
        else webdriver.FirefoxOptions()
    )
    options.page_load_strategy = "eager"
    if config.getoption("--headless"):
        options.add_argument(
            "--headless" if browser == "chrome" else "-headless"
        )

    logger = setup_logger()
    logger.info(
        "Запуск %s через %s для %s", browser, executor, request.node.name
    )
    if executor == "selenoid":
        version = config.getoption("--browser-version")
        if version:
            options.browser_version = version
        options.set_capability(
            "selenoid:options",
            {
                "name": request.node.name,
                "enableVNC": not config.getoption("--headless"),
            },
        )
        session = webdriver.Remote(
            command_executor=config.getoption("--selenoid-url"),
            options=options,
        )
    else:
        factory = (
            webdriver.Chrome if browser == "chrome" else webdriver.Firefox
        )
        session = factory(options=options)

    try:
        request.node.stash[DRIVER_KEY] = session
        session.set_page_load_timeout(60)
        session.set_window_size(1440, 1000)
        yield session
    finally:
        del request.node.stash[DRIVER_KEY]
        session.quit()
        logger.info("Браузер закрыт для %s", request.node.name)


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Сохраняем скриншот до завершения фикстуры driver."""
    outcome = yield
    report = outcome.get_result()
    if not report.failed or report.when not in ("setup", "call"):
        return

    session = item.stash.get(DRIVER_KEY, None)
    if session is None:
        return

    logger = setup_logger()
    logger.error("Ошибка в %s на этапе %s", item.nodeid, report.when)
    try:
        allure.attach(
            session.get_screenshot_as_png(),
            name="Скриншот при падении",
            attachment_type=allure.attachment_type.PNG,
        )
    except Exception:
        # Ошибка снимка не должна скрывать исходную причину падения.
        logger.exception("Не удалось сохранить скриншот")


@pytest.fixture
def catalog(driver, base_url):
    """Открывает каталог через главное меню в новой сессии."""
    HomePage(driver, base_url).open_catalog()
    return ProductsPage(driver, base_url)
