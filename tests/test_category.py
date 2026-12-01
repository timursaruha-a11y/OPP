from src.category import Category
from src.product import Product


def test_category_init(category_smartphones: Category, first_product: Product, second_product: Product):
    assert category_smartphones.name == "Смартфоны"
    assert category_smartphones.description == "Смартфоны, как средство не только коммуникации"
    assert category_smartphones.products == [first_product, second_product]

    assert Category.category_count == 1
    assert Category.product_count == 2


def test_category_counters_multiple(category_smartphones: Category, first_product: Product):
    Category("Телевизоры", "Современные телевизоры", [first_product])

    assert Category.category_count == 2
    assert Category.product_count == 3
