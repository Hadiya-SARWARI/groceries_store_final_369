import sys
from models.product import Product, FreshProduct
from models.customer import Customer
from services.store_manager import StoreManager
from storage.file_handler import FileHandler


def print_menu():
    """Display the main CLI menu."""
    print("\n" + "=" * 40)
    print("   Groceries Store Manager")
    print("=" * 40)
    print("  1. Add Product")
    print("  2. Add Fresh Product")
    print("  3. Remove Product")
    print("  4. Show All Products")
    print("  5. Show Expensive Products")
    print("  6. Show Product Names")
    print("  7. Show Discounted Prices")
    print("  8. Inventory Summary")
    print("  9. Save to JSON")
    print(" 10. Load from JSON")
    print(" 11. Save to CSV")
    print(" 12. Add Customer")
    print("  0. Exit")
    print("=" * 40)


def get_float(prompt):
    """
    Prompt user for a float value with validation.

    Args:
        prompt (str): Input prompt text.

    Returns:
        float or None on invalid input.
    """
    try:
        return float(input(prompt).strip())
    except ValueError:
        print("[ERROR] Please enter a valid number.")
        return None


def get_int(prompt):
    """
    Prompt user for an integer value with validation.

    Args:
        prompt (str): Input prompt text.

    Returns:
        int or None on invalid input.
    """
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("[ERROR] Please enter a valid integer.")
        return None


def main():
    """Main application loop."""
    manager = StoreManager()
    handler = FileHandler()
    manager.show_categories()

    while True:
        print_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            price = get_float("Price: ")
            amount = get_int("Amount: ")
            if name and price is not None and amount is not None:
                try:
                    manager.add_product(Product(name, price, amount))
                except ValueError as e:
                    print(f"[ERROR] {e}")

        elif choice == "2":
            name = input("Name: ").strip()
            price = get_float("Price: ")
            amount = get_int("Amount: ")
            due = input("Due date (YYYY-MM-DD): ").strip()
            if name and price is not None and amount is not None:
                try:
                    manager.add_product(FreshProduct(name, price, amount, due))
                except ValueError as e:
                    print(f"[ERROR] {e}")

        elif choice == "3":
            name = input("Name to remove: ").strip()
            if name:
                manager.remove_product(name)

        elif choice == "4":
            manager.show_products()

        elif choice == "5":
            threshold = get_float("Min price (default 100): ")
            threshold = threshold if threshold is not None else 100.0
            results = list(manager.expensive_products_generator(threshold))
            if results:
                for p in results:
                    print(p)
            else:
                print("No products above that price.")

        elif choice == "6":
            print(manager.product_names())

        elif choice == "7":
            print(manager.discounted_prices())

        elif choice == "8":
            print(manager.get_summary())

        elif choice == "9":
            handler.save_json(manager.products)

        elif choice == "10":
            for item in handler.load_json():
                try:
                    manager.products.append(
                        Product(item["name"], float(item["price"]), int(item["amount"]))
                    )
                except (KeyError, ValueError) as e:
                    print(f"[SKIP] {e}")

        elif choice == "11":
            handler.save_csv(manager.products)

        elif choice == "12":
            name = input("Name: ").strip()
            phone = input("Phone (10 digits): ").strip()
            try:
                manager.add_customer(Customer(name, phone).name)
                print(f"Customer '{name}' added.")
            except ValueError as e:
                print(f"[ERROR] {e}")

        elif choice == "0":
            print("Goodbye!")
            sys.exit(0)

        else:
            print("[ERROR] Invalid choice. Enter a number from the menu.")


if __name__ == "__main__":
    main()