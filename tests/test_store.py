import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.product import Product, FreshProduct
from models.customer import Customer
from services.store_manager import StoreManager


class TestStore(unittest.TestCase):
    """Unit tests for the Groceries Store system."""

    def setUp(self):
        """Set up test fixtures before each test."""
        self.manager = StoreManager()
        self.product = Product("Apple", 5, 10)

    def test_add_product(self):
        """Adding a product increases inventory count by 1."""
        self.manager.add_product(self.product)
        self.assertEqual(len(self.manager.products), 1)

    def test_remove_product(self):
        """Removing a product by name empties the inventory."""
        self.manager.add_product(self.product)
        self.manager.remove_product("Apple")
        self.assertEqual(len(self.manager.products), 0)

    def test_product_name(self):
        """Product name is correctly stored."""
        self.assertEqual(self.product.name, "Apple")

    def test_product_price(self):
        """Product price is correctly stored."""
        self.assertEqual(self.product.price, 5)

    def test_product_amount(self):
        """Product amount is correctly stored."""
        self.assertEqual(self.product.amount, 10)

    def test_negative_price_raises(self):
        """Negative price raises ValueError."""
        with self.assertRaises(ValueError):
            Product("Bad", -10, 5)

    def test_negative_amount_raises(self):
        """Negative amount raises ValueError."""
        with self.assertRaises(ValueError):
            Product("Bad", 10, -1)

    def test_fresh_product_valid_date(self):
        """FreshProduct accepts valid YYYY-MM-DD date."""
        fp = FreshProduct("Milk", 3, 20, "2025-12-01")
        self.assertEqual(fp.due_date, "2025-12-01")

    def test_fresh_product_invalid_date(self):
        """FreshProduct raises ValueError for wrong date format."""
        with self.assertRaises(ValueError):
            FreshProduct("Milk", 3, 20, "01-12-2025")

    def test_customer_valid_phone(self):
        """Customer accepts valid 10-digit phone."""
        c = Customer("Ali", "0912345678")
        self.assertEqual(c.phone, "0912345678")

    def test_customer_invalid_phone(self):
        """Customer raises ValueError for invalid phone."""
        with self.assertRaises(ValueError):
            Customer("Ali", "123")

    def test_expensive_generator(self):
        """Generator yields only products above threshold."""
        self.manager.add_product(Product("Rice", 2, 5))
        self.manager.add_product(Product("Steak", 200, 1))
        result = list(self.manager.expensive_products_generator(100))
        self.assertEqual(len(result), 1)
        self.assertTrue(result[0].price > 100)


if __name__ == "__main__":
    unittest.main()