import pytest

from src.product import Product


def test_product_init(first_product: Product):
    assert first_product.name == "Samsung Galaxy S23 Ultra"
    assert first_product.description == "256GB, Серый цвет, 200MP камера"
    assert first_product.price == 180000.0
    assert first_product.quantity == 5


def test_product_str(first_product: Product):
    assert (
        str(first_product) == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."
    )


def test_product_add(first_product: Product, second_product: Product):
    # 180000.0 * 5 + 210000.0 * 8 = 900000.0 + 1680000.0 = 2580000.0
    assert first_product + second_product == 2580000.0


def test_product_add_invalid_type(first_product: Product):
    with pytest.raises(TypeError):
        _ = first_product + 100


def test_new_product():
    product_data = {
        "name": "Xiaomi Redmi Note 11",
        "description": "1024GB, Синий",
        "price": 31000.0,
        "quantity": 14,
    }
    product = Product.new_product(product_data)
    assert product.name == "Xiaomi Redmi Note 11"
    assert product.description == "1024GB, Синий"
    assert product.price == 31000.0
    assert product.quantity == 14


def test_product_price_setter(first_product: Product, capsys):
    # Установка корректной цены
    first_product.price = 190000.0
    assert first_product.price == 190000.0

    # Попытка установить нулевую или отрицательную цену
    first_product.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert first_product.price == 190000.0

    first_product.price = -500
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert first_product.price == 190000.0


def test_product_zero_quantity():
    with pytest.raises(
        ValueError,
        match="Товар с нулевым количеством не может быть добавлен",
    ):
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)
