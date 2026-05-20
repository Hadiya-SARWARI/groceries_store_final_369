# Groceries Store Management System

A modular Python CLI application for managing grocery store inventory.

---

## Project Structure

```
groceries_store/
├── models/
│   ├── __init__.py
│   ├── product.py        # BaseProduct, Product, FreshProduct
│   └── customer.py       # Customer
├── services/
│   ├── __init__.py
│   └── store_manager.py  # StoreManager, log_action decorator
├── storage/
│   ├── __init__.py
│   └── file_handler.py   # JSON and CSV persistence
├── tests/
│   ├── __init__.py
│   └── test_store.py     # 12 unit tests
├── main.py               # CLI entry point
├── requirements.txt
└── README.md
```

---

## Class Hierarchy

```
BaseProduct (ABC)
    └── Product
            └── FreshProduct

Customer (standalone)

StoreManager ──manages──► [Product]
```

| Relationship | Classes | Type |
|---|---|---|
| Inheritance | FreshProduct → Product → BaseProduct | IS-A |
| Association | StoreManager → Product list | HAS-A |
| Polymorphism | __str__ and to_dict overridden | Method override |
| Encapsulation | All attributes use _ and @property | Data hiding |

---

## Logic Flow

```
main.py
  └── while loop → user input
        ├── Add/Remove Product   → StoreManager
        ├── Filter/Map/Generator → StoreManager
        ├── Save/Load            → FileHandler
        └── Add Customer         → Customer → StoreManager
```

---

## Features

| Feature | Where |
|---|---|
| Encapsulation + @property | product.py, customer.py |
| Inheritance | FreshProduct → Product → BaseProduct |
| Polymorphism | __str__, to_dict overrides |
| Abstract Base Class | BaseProduct in product.py |
| Decorator @log_action | store_manager.py |
| Generator with yield | expensive_products_generator() |
| lambda + filter | high_price_products() |
| lambda + map | product_names(), discounted_prices() |
| Regex validation | FreshProduct (date), Customer (phone) |
| JSON save/load | file_handler.py |
| CSV save/load | file_handler.py |
| list, set, tuple, dict | StoreManager, to_dict() |
| math, sys, os, re, csv, json | Throughout modules |
| 12 unit tests | test_store.py |
| Error handling try/except | main.py, file_handler.py |

---

## Individual Contributions

| Member | Module | Role |
|---|---|---|
| Mariyam | models/ + services/ | Product, FreshProduct, Customer, StoreManager, decorator, generator |
| Hadiya | storage/ + tests/ + main.py | FileHandler, unit tests, CLI interface |

---

## How to Run

```bash
# Run the app
python main.py

# Run all tests
python -m unittest tests/test_store.py -v
```

---

## Requirements

No third-party packages. Python 3.10+ only.
