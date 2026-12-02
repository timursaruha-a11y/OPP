from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Абстрактный базовый класс для всех продуктов."""

    @classmethod
    @abstractmethod
    def new_product(cls, *args, **kwargs):
        """Абстрактный метод создания нового продукта."""
        pass

    @property
    @abstractmethod
    def price(self):
        """Абстрактный геттер цены."""
        pass

    @price.setter
    @abstractmethod
    def price(self, new_price: float):
        """Абстрактный сеттер цены."""
        pass
