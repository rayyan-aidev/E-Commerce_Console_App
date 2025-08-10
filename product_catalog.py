import time
import json
import os
file_path = "E-Commerce_Console_App/product_catalog.json"


class Product:
    def __init__(self, name, id, price, quantity):
        self.name = name
        self.id = id
        self.price = price
        self.quantity = quantity

    def to_dict(self):
        product_data = {
            "id": self.id,
            "price": self.price,
            "quantity": self.quantity
        }
        try:
            with open(file_path, "r") as file:
                product_catalog = json.load(file)
        except (json.decoder.JSONDecodeError, FileNotFoundError):
            product_catalog = {}
        product_catalog[self.name] = product_data
        with open(file_path, "w") as file:
            json.dump(product_catalog, file, indent=4, sort_keys=True)

    def view_product(self, name, choice):
        try:
            with open(file_path, "r") as file:
                product_catalog = json.load(file)
        except (json.decoder.JSONDecodeError, FileNotFoundError):
            product_catalog = {}
        if choice == "1":
            if name in product_catalog:
                product = product_catalog[name]
                print(f"Product Name: {name}")
                print(f"ID: {product['id']}")
                print(f"Price: {product['price']}")
                print(f"Quantity: {product['quantity']}")
            else:
                print("Product not found.")
        elif choice == "2":
            print(f"Product Catalog:\n{product_catalog}")
        else:
            print("Invalid choice. Please select 1 or 2.")

    def delete_product(self, name):
        try:
            with open(file_path, "r") as file:
                product_catalog = json.load(file)
        except (json.decoder.JSONDecodeError, FileNotFoundError):
            product_catalog = {}
        if name in product_catalog:
            del product_catalog[name]
            with open(file_path, "w") as file:
                json.dump(product_catalog, file, indent=4, sort_keys=True)
            print(f"Product '{name}' deleted successfully.")
        else:
            print("Product not found.")

    def update_product(self, name, new_name=None, new_price=None, new_quantity=None):
        try:
            with open(file_path, "r") as file:
                product_catalog = json.load(file)
        except (json.decoder.JSONDecodeError, FileNotFoundError):
            product_catalog = {}

        if name in product_catalog:
            if new_name:
                product_catalog[new_name] = product_catalog.pop(name)
                name = new_name
            if new_price is not None:
                product_catalog[name]['price'] = new_price
            if new_quantity is not None:
                product_catalog[name]['quantity'] = new_quantity

            with open(file_path, "w") as file:
                json.dump(product_catalog, file, indent=4, sort_keys=True)
            print(f"Product '{name}' updated successfully.")
        else:
            print("Product not found.")


print("To go [B]ack.")

command = input("Enter your command:\n1-View products\n2-")
bread = Product("Bread", "001", 1.50, 100)
