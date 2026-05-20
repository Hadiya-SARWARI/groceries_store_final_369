import json
import csv
import os


class FileHandler:
    """Handles saving and loading data via JSON and CSV."""

    @staticmethod
    def save_json(products, filename="products.json"):
        """
        Save products to a JSON file.

        Args:
            products (list): List of Product instances.
            filename (str): Target file path.
        """
        try:
            with open(filename, "w") as f:
                json.dump([p.to_dict() for p in products], f, indent=4)
            print(f"[OK] Saved to {filename}")
        except OSError as e:
            print(f"[ERROR] {e}")

    @staticmethod
    def load_json(filename="products.json"):
        """
        Load products from a JSON file.

        Args:
            filename (str): Source file path.

        Returns:
            list: List of product dicts, or empty list on failure.
        """
        if not os.path.exists(filename):
            return []
        try:
            with open(filename, "r") as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            print(f"[ERROR] Corrupted JSON: {e}")
            return []

    @staticmethod
    def save_csv(products, filename="products.csv"):
        """
        Save products to a CSV file.

        Args:
            products (list): List of Product instances.
            filename (str): Target file path.
        """
        try:
            with open(filename, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Name", "Price", "Amount"])
                for p in products:
                    writer.writerow([p.name, p.price, p.amount])
            print(f"[OK] Saved to {filename}")
        except OSError as e:
            print(f"[ERROR] {e}")

    @staticmethod
    def load_csv(filename="products.csv"):
        """
        Load products from a CSV file.

        Args:
            filename (str): Source file path.

        Returns:
            list: List of product dicts, or empty list on failure.
        """
        if not os.path.exists(filename):
            return []
        try:
            with open(filename, "r") as f:
                return list(csv.DictReader(f))
        except Exception as e:
            print(f"[ERROR] {e}")
            return []