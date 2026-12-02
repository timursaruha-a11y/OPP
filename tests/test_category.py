from src.category import Category
from src.product import Product


def test_category_init(category_smartphones: Category):
    assert category_smartphones.name == "Смартфоны"
    assert (
        category_smartphones.description
        == "Смартфоны, как средство не только коммуникации"
    )
    assert category_smartphones.products == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n"
        "Iphone 15, 210000.0 руб. Остаток: 8 шт."
    )

    assert Category.category_count == 1
    assert Category.product_count == 2


def test_category_str(category_smartphones: Category):
    # 5 + 8 = 13 шт.
    assert str(category_smartphones) == "Смартфоны, количество продуктов: 13 шт."


def test_category_counters_multiple(
    category_smartphones: Category, first_product: Product
):
    Category("Телевизоры", "Современные телевизоры", [first_product])

    assert Category.category_count == 2
    assert Category.product_count == 3


def test_add_product(category_smartphones: Category):
    new_product = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)
    category_smartphones.add_product(new_product)

    assert Category.product_count == 3
    assert (
        "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт."
        in category_smartphones.products
    )


def test_middle_price(category_smartphones: Category):
    # (180000.0 + 210000.0) / 2 = 195000.0
    assert category_smartphones.middle_price() == 195000.0


def test_middle_price_empty_category():
    empty_category = Category("Пустая категория", "Нет товаров", [])
    assert empty_category.middle_price() == 0
