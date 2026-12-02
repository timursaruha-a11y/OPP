from src.product import Product


class Category:
    """Класс для представления категории товаров."""

    name: str
    description: str
    __products: list[Product]

    category_count = 0
    product_count = 0

    def __init__(
        self, name: str, description: str, products: list[Product] | None = None
    ):
        self.name = name
        self.description = description
        self.__products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def __str__(self) -> str:
        """Возвращает строковое представление категории с общим остатком товаров."""
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def add_product(self, product: Product) -> None:
        """Добавляет товар или его наследника в приватный список категории."""
        if not isinstance(product, Product):
            raise TypeError(
                "Добавить можно только объект класса Product или его наследников"
            )
        self.__products.append(product)
        Category.product_count += 1

    def middle_price(self) -> float:
        """Подсчитывает средний ценник всех товаров в категории."""
        try:
            return sum(product.price for product in self.__products) / len(
                self.__products
            )
        except ZeroDivisionError:
            return 0

    @property
    def products(self) -> str:
        """Возвращает строку со списком всех товаров категории."""
        return "\n".join(str(product) for product in self.__products)
