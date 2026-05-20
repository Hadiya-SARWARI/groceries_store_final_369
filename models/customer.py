import re


class Customer:
    """Represents a store customer."""

    def __init__(self, name, phone):
        """
        Args:
            name (str): Customer full name.
            phone (str): 10-digit phone number.
        """
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string.")
        if not re.match(r"^\d{10}$", phone):
            raise ValueError("Phone must be exactly 10 digits.")
        self._name = name
        self._phone = phone

    @property
    def name(self):
        """Return customer name."""
        return self._name

    @property
    def phone(self):
        """Return customer phone."""
        return self._phone

    def __str__(self):
        """Return human-readable customer info."""
        return f"{self._name} - {self._phone}"

    def to_dict(self):
        """Serialize customer to dictionary."""
        return {"name": self._name, "phone": self._phone}