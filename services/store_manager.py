import math
from models.product import Product


def log_action(func):
    """Decorator that logs every function call."""
    def wrapper(*args, **kwargs):
        print(f"[LOG] Running: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


class StoreManager:
    """Manages the grocery store inventory and customers."""

    _categories = ("Fresh", "Packaged", "Frozen", "Beverages", "Dairy")

    def __init__(self):
        """Initialize StoreManager with empty inventory."""
        self.products = []
        self._customers = set()

    @log_action
    def add_product(self, product):
        """
        Add a product to inventory.

        Args:
            product (Product): Product instance to add.
        """
        if not isinstance(product, Product):
            raise TypeError("Only Product instances can be added.")
        self.products.append(product)

    @log_action
    def remove_product(self, name):
        """
        Remove a product by name.

        Args:
            name (str): Name of the product to remove.
        """
        self.products = [p for p in self.products if p.name.lower() != name.lower()]

    def add_customer(self, name):
        """
        Register a unique customer name.

        Args:
            name (str): Customer name.
        """
        self._customers.add(name)

    def show_products(self):
        """Print all products in inventory."""
        if not self.products:
            print("No products in inventory.")
        for p in self.products:
            print(p)

    def show_categories(self):
        """Display all available product categories."""
        print("Categories:", ", ".join(self._categories))

    def get_summary(self):
        """
        Return inventory summary.

        Returns:
            dict: count, total_value, avg_price, sqrt_count.
        """
        if not self.products:
            return {"count": 0, "total_value": 0, "avg_price": 0}
        total = sum(p.price * p.amount for p in self.products)
        return {
            "count": len(self.products),
            "total_value": round(total, 2),
            "avg_price": round(total / len(self.products), 2),
            "sqrt_count": math.floor(math.sqrt(len(self.products)))
        }

    def expensive_products_generator(self, threshold=100.0):
        """
        Generator that yields products above a price threshold.

        Args:
            threshold (float): Minimum price. Default 100.

        Yields:
            Product: Products with price > threshold.
        """
        for p in self.products:
            if p.price > threshold:
                yield p

    def high_price_products(self, threshold=100.0):
        """
        Return products above threshold using filter and lambda.

        Args:
            threshold (float): Minimum price.

        Returns:
            list: Filtered products.
        """
        return list(filter(lambda p: p.price > threshold, self.products))

    def product_names(self):
        """
        Return all product names using map and lambda.

        Returns:
            list: Product name strings.
        """
        return list(map(lambda p: p.name, self.products))

    def discounted_prices(self, discount=0.1):
        """
        Return discounted prices using map and lambda.

        Args:
            discount (float): Discount rate between 0 and 1.

        Returns:
            list: List of (name, discounted_price) tuples.
        """
        return list(map(lambda p: (p.name, round(p.price * (1 - discount), 2)), self.products))