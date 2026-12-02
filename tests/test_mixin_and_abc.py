import pytest

from src.base_product import BaseProduct
from src.lawn_grass import LawnGrass
from src.mixin_log import MixinLog
from src.product import Product
from src.smartphone import Smartphone


def test_base_product_is_abstract():
    """Проверка, что нельзя создать экземпляр абстрактного класса BaseProduct."""
    with pytest.raises(TypeError):
        BaseProduct()


def test_inheritance_from_base_and_mixin():
    """Проверка цепочки наследования BaseProduct и MixinLog для всех продуктов."""
    assert issubclass(Product, BaseProduct)
    assert issubclass(Product, MixinLog)
    assert issubclass(Smartphone, BaseProduct)
    assert issubclass(LawnGrass, BaseProduct)


def test_mixin_log_product_output(capsys):
    """Проверка вывода информации в консоль при создании Product."""
    product = Product("Продукт1", "Описание продукта", 1200, 10)
    captured = capsys.readouterr()
    assert "Product('Продукт1', 'Описание продукта', 1200, 10)" in captured.out
    assert repr(product) == "Product('Продукт1', 'Описание продукта', 1200, 10)"


def test_mixin_log_subclasses_output(capsys):
    """Проверка вывода информации в консоль при создании Smartphone и LawnGrass."""
    Smartphone("Samsung", "Описание", 50000.0, 3, 95.5, "S23", 256, "Серый")
    captured_phone = capsys.readouterr()
    assert "Smartphone('Samsung', 'Описание', 50000.0, 3" in captured_phone.out

    LawnGrass("Трава", "Описание травы", 500.0, 10, "Россия", "7 дней", "Зеленый")
    captured_grass = capsys.readouterr()
    assert "LawnGrass('Трава', 'Описание травы', 500.0, 10" in captured_grass.out
