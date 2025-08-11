def product_catalog():
    import time
    import json
    import os
    file_path = "E-Commerce_Console_App/product_catalog.json"
    user_profile_path = "E-Commerce_Console_App/user_profile.json"

    with open(user_profile_path, "r") as file:
        user_data = json.load(file)
    cart_file_path = f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart/cart_contents.json"
    cart_total_file_path = f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart/cart_total.json"

    class Product:
        def __init__(self, name, id, price, quantity, taxable):
            self.name = name
            self.id = id
            self.price = price
            self.quantity = quantity
            self.taxable = taxable

        def add_product(self):
            product_data = {
                "id": self.id,
                "price": self.price,
                "quantity": self.quantity,
                "Taxable": self.taxable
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
                product_name = input(
                    "Enter the product name: ").strip().title()
                if product_name in product_catalog:
                    product = product_catalog[product_name]
                    print(f"Product Name: {product_name}")
                    print(f"ID: {product['id']}")
                    print(f"Price: {product['price']}")
                    print(f"Quantity: {product['quantity']}")
                    print(f"Taxable: {product['Taxable']}")
                else:
                    print("Product not found.")
            elif view_command == "2":
                print("Product Catalog:")
                for product_name, product in product_catalog.items():
                    print(f"Name: {product_name}")
                    print(f"ID: {product['id']}")
                    print(f"Price: {product['price']}")
                    print(f"Quantity: {product['quantity']}")
                    print(f"Taxable: {product['Taxable']}")
                    print("--------------------")
                    time.sleep(0.5)
            else:
                print("Invalid choice. Please select 1 or 2.")

        @classmethod
        def delete_product(cls, name):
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

        @classmethod
        def update_product(cls, name, new_name=None, new_price=None, new_quantity=None):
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

            elif command == "2":
                if not os.path.exists("E-Commerce_Console_App/Carts"):
                    os.makedirs("E-Commerce_Console_App/Carts")
                if not os.path.exists(f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart"):
                    os.makedirs(
                        f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart")
                product_name = input(
                    "Enter the product name to add to cart: ").strip().title()
                product_quantity = int(input("Enter the quantity:").strip())
                try:
                    with open(file_path, "r") as file:
                        product_catalog = json.load(file)
                except (json.decoder.JSONDecodeError, FileNotFoundError):
                    print("Product catalog is empty or not found.")
                if product_name in product_catalog:
                    try:
                        with open(cart_file_path, "r") as cart_file:
                            cart_contents = json.load(cart_file)
                    except (FileNotFoundError, json.JSONDecodeError):
                        cart_contents = {}
                    try:
                        with open(cart_total_file_path, "r") as cart_file:
                            cart_total = json.load(cart_file)
                    except (FileNotFoundError, json.JSONDecodeError):
                        cart_total = {}

                    cart_contents[product_name] = {
                        "Product_ID": product_catalog[product_name]["id"], "Quantity": product_quantity, "Price": (product_catalog[product_name]["price"] * product_quantity), "Taxable": product_catalog[product_name]["Taxable"]
                    }
                    cart_total = {"Product Prices": sum(
                        item["Price"] for item in cart_contents.values())}
                    cart_total.update({"Tax": cart_total["Product Prices"] *
                                       0.05 if product_catalog[product_name]["Taxable"] == "True" else 0})
                    cart_total.update(
                        {"Total": cart_total["Product Prices"] + cart_total["Tax"]})

                    with open(cart_file_path, "w") as cart_file:
                        json.dump(cart_contents, cart_file,
                                  indent=4, sort_keys=True)

                    with open(cart_total_file_path, "w") as cart_total_file:
                        json.dump(cart_total, cart_total_file,
                                  indent=4, sort_keys=True)

                    print(f"Product '{product_name}' added to cart.")
                else:
                    print("Product not found.")
            elif command == "3":
                break
            else:
                print("Invalid command. Please try again.")

        elif user_data["ID"].startswith("A"):
            command = input(
                "Enter your command:\n1-Add product\n2-View products\n3-Delete product\n4-Update product\n5-Exit\n").strip()

            if command == "1":
                product_names = input(
                    "Enter product names(comma-separated): ").strip().replace(" ", "").split(",")
                product_ids = input(
                    "Enter product ID(comma-separated): ").strip().replace(" ", "").split(",")
                prices = input(
                    "Enter product prices(comma-separated): ").strip().replace(" ", "").split(",")
                quantities = input(
                    "Enter product quantities(comma-separated): ").strip().replace(" ", "").split(",")
                taxable_list = []
                for product_name in product_names:
                    taxable = "False" if product_name.title() == "Bread" or product_name.title() == "Water" or product_name.title() == "Milk" or product_name.title(
                    ) == "Eggs" or product_name.title() == "Flour" or product_name.title() == "Rice" or product_name.title() == "Salt" else "True"
                    taxable_list.append(taxable)

                for name, id, price, quantity, taxable in zip(product_names, product_ids, prices, quantities, taxable_list):
                    new_product = Product(name.strip().title(), id.strip(), float(
                        price.strip()), int(quantity.strip()), taxable)
                    new_product.add_product()
                    print(
                        f"Product '{name.strip().title()}' added successfully.")

            elif command == "2":
                Product.view_product()

            elif command == "3":
                product_name = input(
                    "Enter the product name to delete: ").strip().title()
                Product.delete_product(product_name)

            elif command == "4":
                product_name = input(
                    "Enter the product name to update: ").strip().title()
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
