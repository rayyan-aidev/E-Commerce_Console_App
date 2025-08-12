def cart():
    import json
    import os
    import time
    import checkout

    user_profile_path = "E-Commerce_Console_App/user_profile.json"
    with open(user_profile_path, "r") as file:
        user_data = json.load(file)
    product_catalog_file_path = "E-Commerce_Console_App/product_catalog.json"
    cart_file_path = f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart/cart_contents.json"
    cart_total_file_path = f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart/cart_total.json"

    while True:
        print("\n---Cart---")
        command = input(
            "1-Add items to cart\n2-Remove items from cart\n3-View cart\n4-Go to checkout\n5-Exit\n").strip()
        if command == "1":
            if not os.path.exists("E-Commerce_Console_App/Carts"):
                os.makedirs("E-Commerce_Console_App/Carts")
            if not os.path.exists(f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart"):
                os.makedirs(
                    f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart")
            product_name = input(
                "Enter the product name to add to cart: ").strip().title()
            product_quantity = int(input("Enter the quantity:").strip())
            try:
                with open(product_catalog_file_path, "r") as file:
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
                cart_total["Product Prices"] = sum(
                    item["Price"] for item in cart_contents.values())
                if cart_total:
                    tax = float(cart_total.get("Tax", 0))
                else:
                    tax = 0
                cart_total.update({"Tax": tax + (cart_total["Product Prices"] *
                                   0.05 if product_catalog[product_name]["Taxable"] == "True" else 0)})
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
        elif command == "2":
            delete_command = input(
                "1-Delete one product\n2-Clear whole cart\n").strip()
            if delete_command == "1":
                product_name = input(
                    "Enter the product name to remove: ").strip().title()
                if not os.path.exists(f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart"):
                    print("Cart doesnt exist.")
                    continue
                else:
                    try:
                        with open(cart_file_path, "r") as cart_file:
                            cart_contents = json.load(cart_file)
                    except (FileNotFoundError, json.JSONDecodeError):
                        cart_contents = {}
                if product_name in cart_contents:
                    del cart_contents[product_name]
                    with open(cart_file_path, "w") as file:
                        json.dump(cart_contents, file,
                                  indent=4, sort_keys=True)
                    try:
                        with open(cart_total_file_path, "r") as cart_total_file:
                            cart_total = json.load(cart_total_file)
                    except (FileNotFoundError, json.JSONDecodeError):
                        cart_total = {}
                    cart_total["Product Prices"] = sum(
                        item["Price"] for item in cart_contents.values())
                    if cart_total:
                        tax = float(cart_total.get("Tax", 0))
                    else:
                        tax = 0
                    for name in cart_contents.keys():
                        cart_total.update({"Tax": tax + (cart_total["Product Prices"] *
                                                         0.05 if product_catalog[name]["Taxable"] == "True" else 0)})
                    cart_total.update(
                        {"Total": cart_total["Product Prices"] + cart_total["Tax"]})
                    with open(cart_total_file_path, "w") as cart_total_file:
                        json.dump(cart_total, cart_total_file,
                                  indent=4, sort_keys=True)
                    print(f"Product '{product_name}' removed from your cart.")
                else:
                    print("Product not found in your cart.")
            elif delete_command == "2":
                if not os.path.exists(f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart"):
                    print("Cart doesnt exist.")
                    continue
                else:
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
                if cart_contents and cart_total:
                    cart_contents.clear()
                    cart_total.clear()
                    with open(cart_file_path, "w") as file:
                        json.dump(cart_contents, file,
                                  indent=4, sort_keys=True)
                    with open(cart_total_file_path, "w") as cart_file:
                        json.dump(cart_total, cart_file,
                                  indent=4, sort_keys=True)
                    print("Your cart has been cleared.")
                else:
                    print("Your cart is already empty.")
            else:
                print("Invalid command.")
        elif command == "3":
            if not os.path.exists(f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart"):
                print("Cart doesnt exist.")
                continue
            else:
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
            view_command = input(
                "1-View one product\n2-View all products\n3-View total\n").strip()
            if view_command == "1":
                product_name = input(
                    "Enter the product name to view: ").strip().title()
                if product_name in cart_contents:
                    details = cart_contents[product_name]
                    print(f"Product Name: {product_name}")
                    print(f"ID: {details['Product_ID']}")
                    print(f"Price: {details['Price']}")
                    print(f"Quantity: {details['Quantity']}")
                    print(f"Taxable: {details['Taxable']}")
                else:
                    print("Product not found in your cart.")
            elif view_command == "2":
                print("Your Cart:")
                for product_name, details in cart_contents.items():
                    print(f"Product Name: {product_name}")
                    print(f"ID: {details['Product_ID']}")
                    print(f"Price: {details['Price']}")
                    print(f"Quantity: {details['Quantity']}")
                    print(f"Taxable: {details['Taxable']}")
                    print("-" * 10)
                    time.sleep(0.5)
            elif view_command == "3":
                print("Total:")
                for key, value in cart_total.items():
                    print(f"{key}: {value}")
                time.sleep(0.5)
            else:
                print("invalid command.")
                continue
        elif command == "4":
            checkout.checkout_system()
        elif command == "5":
            break
        else:
            print("Please enter a valid command.")
    print("Exiting cart management.")
    time.sleep(1)
