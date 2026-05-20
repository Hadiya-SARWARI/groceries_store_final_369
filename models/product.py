from abc import ABC, abstractmethod
import re


class BaseProduct(ABC):

    @abstractmethod
    def to_dict(self):
        """Serialize product to dictionary."""
        pass

    @abstractmethod
    def __str__(self):
        """Return string representation."""
        pass


class Product(BaseProduct):
    """Represents a generic store product."""

    def __init__(self, name, price, amount):
        """
        Args:
            name (str): Product name.
            price (float): Product price, must be >= 0.
            amount (int): Stock quantity, must be >= 0.
        """
        self._name = name
        self.price = price
        self.amount = amount

    @property
    def name(self):
        """Return product name."""
        return self._name

    @property
    def price(self):
        """Return product price."""
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = value

    @property
    def amount(self):
        """Return product amount."""
        return self._amount

    @amount.setter
    def amount(self, value):
        if value < 0:
            raise ValueError("Amount cannot be negative.")
        self._amount = value

    def __str__(self):
        """Return human-readable product string."""
        return f"{self._name} - ${self._price} - Amount: {self._amount}"

    def to_dict(self):
        """Serialize product to dictionary."""
        return {"name": self._name, "price": self._price, "amount": self._amount}


class FreshProduct(Product):
    """A perishable product with an expiry date."""

    def __init__(self, name, price, amount, due_date):
        """
        Args:
            name (str): Product name.
            price (float): Product price.
            amount (int): Stock quantity.
            due_date (str): Expiry date in YYYY-MM-DD format.
        """
        super().__init__(name, price, amount)
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", due_date):
            raise ValueError("Due date must be YYYY-MM-DD")
        self.due_date = due_date

    def __str__(self):
        """Return string including due date."""
        return f"{self._name} - ${self._price} - Amount: {self._amount} - Due: {self.due_date}"

    def to_dict(self):
        """Serialize FreshProduct including due_date."""
        data = super().to_dict()
        data["due_date"] = self.due_date
        return data