import pytest

from src.category import Category
from src.lawn_grass import LawnGrass
from src.smartphone import Smartphone


def test_smartphone_init(smartphone1: Smartphone):
    assert smartphone1.name == "Samsung Galaxy S23 Ultra"
    assert smartphone1.description == "256GB, Серый цвет, 200MP камера"
    assert smartphone1.price == 180000.0
    assert smartphone1.quantity == 5
    assert smartphone1.efficiency == 95.5
    assert smartphone1.model == "S23 Ultra"
    assert smartphone1.memory == 256
    assert smartphone1.color == "Серый"


def test_lawn_grass_init(grass1: LawnGrass):
    assert grass1.name == "Газонная трава"
    assert grass1.description == "Элитная трава для газона"
    assert grass1.price == 500.0
    assert grass1.quantity == 20
    assert grass1.country == "Россия"
    assert grass1.germination_period == "7 дней"
    assert grass1.color == "Зеленый"


def test_add_same_subclass(smartphone1: Smartphone, smartphone2: Smartphone):
    assert smartphone1 + smartphone2 == 2580000.0


def test_add_different_classes_raises(smartphone1: Smartphone, grass1: LawnGrass):
    with pytest.raises(TypeError):
        _ = smartphone1 + grass1


def test_category_add_subclass(
    category_smartphones: Category, smartphone1: Smartphone, grass1: LawnGrass
):
    category_smartphones.add_product(smartphone1)
    category_smartphones.add_product(grass1)
    assert Category.product_count == 4


def test_category_add_invalid_object(category_smartphones: Category):
    with pytest.raises(TypeError):
        category_smartphones.add_product("Не продукт")
