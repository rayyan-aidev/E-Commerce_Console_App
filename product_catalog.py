def product_catalog():
    import time
    import json
    import os
    file_path = "E-Commerce_Console_App/product_catalog.json"
    user_profile_path = "E-Commerce_Console_App/user_profile.json"

    class Product:
        def __init__(self, name, id, price, quantity):
            self.name = name
            self.id = id
            self.price = price
            self.quantity = quantity

        def add_product(self):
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

        @classmethod
        def view_product(cls):
            try:
                with open(file_path, "r") as file:
                    product_catalog = json.load(file)
            except (json.decoder.JSONDecodeError, FileNotFoundError):
                product_catalog = {}
            view_command = input(
                "1-View one product\n2-View all products\n").strip()
            if view_command == "1":
                product_name = input("Enter the product name: ").strip()
                if product_name in product_catalog:
                    product = product_catalog[product_name]
                    print(f"Product Name: {product_name}")
                    print(f"ID: {product['id']}")
                    print(f"Price: {product['price']}")
                    print(f"Quantity: {product['quantity']}")
                else:
                    print("Product not found.")
            elif view_command == "2":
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

    while True:
        print("---Product Catalog---")
        try:
            with open(user_profile_path, "r") as file:
                user_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            print("User profile not found. Please log in first.")
        if user_data["ID"].startswith("U"):
            command = input(
                "Enter your command:\n1-View products\n2-Add to cart\n3-Exit\n").strip()
            if command == "1":
                Product.view_product()
        elif user_data["ID"].startswith("A"):
            command = input(
                "Enter your command:\n1-Add product\n2-View products\n3-Delete product\n4-Update product\n5-Exit\n").strip()
            if command == "1":
                name = input("Enter product name: ").strip()
                id = input("Enter product ID: ").strip()
                price = float(input("Enter product price: "))
                quantity = int(input("Enter product quantity: "))
                new_product = Product(name, id, price, quantity)
                new_product.add_product()
                print(f"Product '{name}' added successfully.")
            elif command == "2":
                Product.view_product()
            elif command == "3":
                product_name = input(
                    "Enter the product name to delete: ").strip()
                Product.delete_product(product_name)
            elif command == "4":
                product_name = input(
                    "Enter the product name to update: ").strip()
                new_name = input(
                    "Enter new name (or press Enter to skip): ").strip() or None
                new_price = input("Enter new price (or press Enter to skip): ")
                new_price = float(new_price) if new_price else None
                new_quantity = input(
                    "Enter new quantity (or press Enter to skip): ")
                new_quantity = int(new_quantity) if new_quantity else None
                Product.update_product(
                    product_name, new_name, new_price, new_quantity)
            elif command == "5":
                break
            else:
                print("Invalid command.")
    bread = Product("Bread", "001", 1.50, 100)
