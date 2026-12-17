import unittest, os
from classes import Product, Customer, Cart
from shop import Shop
from serialize import Storage

class TestShop(unittest.TestCase):
    # Тестовые данные
    def setUp(self):
        self.old_file = Storage.FILE
        Storage.FILE = "test_shop_data.json"
        if os.path.exists(Storage.FILE):
            os.remove(Storage.FILE)
        self.s = Shop()
        self.s.products = {1: Product(1, "T", 100, 5, "C")}
        self.s.customers = {1: Customer(1, "U")}
        self.s.user = self.s.customers[1]
        self.s.cart = Cart()
    # Удалние тестовых данных
    def tearDown(self):
        # Удаляем тестовый файл и возвращаем рабочий
        if os.path.exists(Storage.FILE):
            os.remove(Storage.FILE)
        Storage.FILE = self.old_file

# Проверка корректности рассчёта скидки при различных суммах заказа
    def test_discount(self):
        self.assertEqual(self.s.discount(10000), 0)
        self.assertEqual(self.s.discount(25000), 1250)
        self.assertEqual(self.s.discount(60000), 6000)
# Корректность добавления товара в корзину
    def test_add_cart(self):
        self.s.add_to_cart(1, 3)
        self.assertEqual(self.s.cart.items[1], 3)
# Несуществующий товар
    def test_bad_add(self):
        with self.assertRaises(ValueError):
            self.s.add_to_cart(99, 1)
# Попытка заказать больше, чем есть
    def test_low_stock(self):
        with self.assertRaises(ValueError):
            self.s.add_to_cart(1, 6)
# Оформление заказа
    def test_checkout_ok(self):
        self.s.add_to_cart(1, 2)
        o = self.s.checkout()
        self.assertEqual(o.final, 200)
        self.assertEqual(self.s.products[1].quantity, 3)


if __name__ == "__main__":
    unittest.main()