# Store Management System

A simple Store Management System built with Python using Object-Oriented Programming (OOP) principles.

This project allows users to manage products through a command-line interface (CLI), including adding, removing, searching, purchasing, displaying, saving, and loading products.

## Features

- Add new products
- Remove products by ID or name
- Search products by ID or name
- Purchase products by ID or name
- Check and manage product stock
- Prevent duplicate product IDs
- Handle insufficient stock
- Validate negative or invalid quantities and prices
- Display all available products
- Save products to a JSON file
- Load products from a JSON file
- Handle invalid or missing JSON files
- Custom exception handling
- Interactive command-line menu

## Project Structure

Store-Management-System/
│
├── main.py
├── product.py
├── store.py
├── exceptions.py
├── products.json
└── README.md

## How It Works

The project is divided into several classes and modules:

### Product

The "Product" class represents a product in the store.

Each product contains:

- "id"
- "name"
- "price"
- "stock"

It also provides methods for:

- Buying products
- Adding stock
- Updating prices
- Converting product data to a dictionary
- Displaying product information

### Example:

product = Product(1, "Book", 120, 5)

product.buy(2)
product.add_stock(5)
product.update_price(140)

### Store

The "Store" class manages the collection of products.

It provides methods for:

- "add_product()"
- "remove_product()"
- "search_product()"
- "buy_product()"
- "show_products()"
- "save()"
- "load()"

Products are stored in:

self.products = []

The store can search and manage products using either their ID or name.

### Custom Exceptions

The project uses custom exceptions to handle different errors:

StoreError
├── OutOfStockError
├── NegativeValueError
├── ProductNotFoundError
├── DuplicateProductError
├── InvalidFileError
└── InvalidMenuChoiceError

These exceptions help separate different types of errors and make the program easier to manage.

### Data Persistence

Product information can be saved to a JSON file using:

store.save()

The products are converted into dictionaries before being stored as JSON.

Example data structure:

[
    {
        "id": 1,
        "product_name": "Book",
        "product_price": 120,
        "product_stock": 5
    }
]

Previously saved products can be loaded using:

store.load()

When loading, the JSON data is converted back into "Product" objects.

### Error Handling

The project uses "try/except" in the CLI to prevent expected errors from terminating the program.

For example:

try:
    print(store.buy_product(product_id=1, quantity=5))

except ProductNotFoundError as e:
    print(e)

except OutOfStockError as e:
    print(e)

This allows the program to display an error message and continue running.

## Menu

When the program starts, an interactive menu is displayed:

______STORE MENU______

1. Add product
2. Remove product
3. Search product
4. Buy product
5. Show products
6. Save
7. Load
0. Exit

For removing, searching, and buying products, the user can choose whether to search by:

1. ID
2. Name

### Technologies

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- Exception Handling
- Command-Line Interface (CLI)

## How to Run

Clone the repository and run:

python main.py

Make sure all Python files are in the same project directory.

## Learning Goals

This project was built to practice and improve understanding of:

- Classes and objects
- Encapsulation and object interaction
- Methods and constructors
- Lists of objects
- Custom exceptions
- "try/except"
- "raise"
- File handling
- JSON serialization and deserialization
- Command-line applications
- Basic project structure

## Future Improvements

Possible improvements for future versions:

- Add automated tests
- Improve input validation
- Add a more advanced CLI
- Add product update/delete options with a cleaner interface
- Improve file handling and data validation
- Add a graphical user interface (GUI)
- Add database support

### Author : ALI KARAMI

This project was created as a Python practice
