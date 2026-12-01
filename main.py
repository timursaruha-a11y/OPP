from src.category import Category
from src.product import Product

if __name__ == "__main__":
    # Создание товаров
    product1 = Product(
        "Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5
    )
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    # Проверка атрибутов товаров
    print(product1.name)
    print(product1.description)
    print(product1.price)
    print(product1.quantity)

    print(product2.name)
    print(product2.description)
    print(product2.price)
    print(product2.quantity)

    print(product3.name)
    print(product3.description)
    print(product3.price)
    print(product3.quantity)

    # Проверка строкового представления товаров (__str__)
    print(str(product1))
    print(str(product2))
    print(str(product3))

    # Создание первой категории и проверка её атрибутов
    category1 = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3],
    )

    print(category1.name == "Смартфоны")
    print(category1.description)
    print(len(category1.products))
    print(category1.category_count)
    print(category1.product_count)
    print(str(category1))
    print(category1.products)

    # Проверка сложения товаров (__add__)
    print(product1 + product2)
    print(product1 + product3)
    print(product2 + product3)

    # Создание 4-го товара и проверка создания второй категории
    product4 = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)

    category2 = Category(
        "Телевизоры",
        "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
        [product4],
    )
    print(category2.name)
    print(category2.description)
    print(len(category2.products))
    print(category2.products)
    print(Category.category_count)
    print(Category.product_count)

    # Проверка добавления товара в первую категорию
    category1.add_product(product4)
    print(category1.products)
    print(category1.product_count)

    # Проверка класс-метода new_product и сеттера цены
    new_product = Product.new_product(
        {
            "name": "Samsung Galaxy S23 Ultra",
            "description": "256GB, Серый цвет, 200MP камера",
            "price": 180000.0,
            "quantity": 5,
        }
    )
    print(new_product.name)
    print(new_product.description)
    print(new_product.price)
    print(new_product.quantity)

    new_product.price = 800
    print(new_product.price)

    new_product.price = -100
    print(new_product.price)

    new_product.price = 0
    print(new_product.price)
