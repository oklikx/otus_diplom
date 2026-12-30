"""API-01–07. Проверки каталога Automation Exercise."""

import re

import allure
import pytest

pytestmark = [
    allure.epic("Automation Exercise"),
    allure.feature("API каталога товаров"),
    pytest.mark.regression,
]


@pytest.mark.smoke
@allure.title("API-01. Каталог содержит непустой список объектов")
def test_products_list(products):
    """Проверяет тип каждой записи в списке товаров."""
    with allure.step("Проверить тип каждой записи каталога"):
        for product in products:
            assert isinstance(product, dict), product


@allure.title("API-02. Идентификаторы товаров положительные и уникальные")
def test_product_ids(products):
    """Проверяет целочисленные ID товаров и отсутствие дублей."""
    ids = set()
    with allure.step("Проверить тип, значение и уникальность каждого id"):
        for product in products:
            product_id = product["id"]
            assert type(product_id) is int and product_id > 0, product
            assert product_id not in ids, f"Повторяется id={product_id}"
            ids.add(product_id)


@allure.title("API-03. У каждого товара заполнено название")
def test_product_names(products):
    """Исключает пустые названия и строки из одних пробелов."""
    with allure.step("Проверить названия после удаления пробелов по краям"):
        for product in products:
            name = product["name"]
            assert isinstance(name, str) and name.strip(), product


@allure.title("API-04. Цена указана в рупиях и больше нуля")
def test_product_prices(products):
    """Проверяет формат цен и положительную сумму в рупиях."""
    with allure.step("Проверить формат Rs. и положительную целую сумму"):
        for product in products:
            price = product["price"]
            assert isinstance(price, str), product
            match = re.fullmatch(r"Rs\. ([0-9]+)", price)
            assert match and int(match.group(1)) > 0, product


@allure.title("API-05. Категория и аудитория товара заполнены")
def test_product_categories(products):
    """Проверяет категории и аудитории всех товаров."""
    with allure.step("Проверить вложенные поля категории у всех товаров"):
        for product in products:
            category = product["category"]["category"]
            audience = product["category"]["usertype"]["usertype"]
            assert isinstance(category, str) and category.strip(), product
            assert isinstance(audience, str) and audience.strip(), product

    with allure.step("Сверить категорию и аудиторию Blue Top"):
        matches = [p for p in products if p["name"] == "Blue Top"]
        assert len(matches) == 1
        details = matches[0]["category"]
        assert details["category"] == "Tops"
        assert details["usertype"]["usertype"] == "Women"


@allure.title("{case_id}. Данные товара {name}")
@pytest.mark.parametrize(
    "case_id, product_id, name, brand, price",
    [
        ("API-06", 1, "Blue Top", "Polo", "Rs. 500"),
        ("API-07", 2, "Men Tshirt", "H&M", "Rs. 400"),
    ],
)
def test_product_details(products, case_id, product_id, name, brand, price):
    """Сверяет товар по ID с контрольными данными каталога."""
    with allure.step(f"Найти единственный товар с id={product_id}"):
        matches = [p for p in products if p["id"] == product_id]
        assert len(matches) == 1
        product = matches[0]

    with allure.step("Сверить название, бренд и цену"):
        assert product["name"] == name
        assert product["brand"] == brand
        assert product["price"] == price
