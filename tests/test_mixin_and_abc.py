import pytest

from src.base_product import BaseProduct
from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone


def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct()


def test_mixin_log_product(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)
    captured = capsys.readouterr()
    assert "Product('Продукт1', 'Описание продукта', 1200, 10)" in captured.out


def test_mixin_log_subclasses(capsys):
    Smartphone("Samsung", "Описание", 50000.0, 3, 95.5, "S23", 256, "Серый")
    captured_phone = capsys.readouterr()
    assert "Smartphone('Samsung', 'Описание', 50000.0, 3" in captured_phone.out

    LawnGrass("Трава", "Описание травы", 500.0, 10, "Россия", "7 дней", "Зеленый")
    captured_grass = capsys.readouterr()
    assert "LawnGrass('Трава', 'Описание травы', 500.0, 10" in captured_grass.out
