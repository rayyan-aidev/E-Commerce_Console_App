def checkout_system():
    import json
    import time
    from datetime import datetime
    import random
    import os
    import csv
    user_file_path = "E-Commerce_Console_App/user_profile.json"
    try:
        with open(user_file_path, "r") as file:
            user_data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("please login again")
        return

    cart_total_file_path = f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart/cart_total.json"
    cart_contents_file_path = f"E-Commerce_Console_App/Carts/{user_data['ID']}_Cart/cart_contents.json"
    product_catalog_file_path = "E-Commerce_Console_App/product_catalog.json"
    try:
        with open(cart_total_file_path, "r") as file:
            cart_total = json.load(file)
        with open(cart_contents_file_path, "r") as file:
            cart_contents = json.load(file)
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        print("Cart is empty.")
        return
    if not cart_contents:
        print("Cart is empty.")
        return
    try:
        with open(product_catalog_file_path, "r") as file:
            product_catalog = json.load(file)
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        print("Product catalog is empty")
        return

    def promo_codes(func):
        def wrapper(*args, **kwargs):
            global discount
            global discounted_total
            discount = random.choice(
                [0, 0, 0, 10, 10, 20, 20, 15, 15, 15, 50, 50, 100, 75])
            total = cart_total.get("Total", 0)
            discounted_total = total - (total * (discount/100))
            print(
                f"\n🎉 Promo code applied! You got {discount}% off. New total: Rs.{discounted_total:.2f}")
            # Pass the discounted total to checkout
            payment_successful = func(
                args[0], args[1], args[2], discounted_total, discount
            )
            return payment_successful
        return wrapper

    def print_receipt(total, method, last4=None, discount=None):
        print("\n🧾 Receipt")
        print("-" * 30)
        for product_name, details in cart_contents.items():
            print(f"Product Name: {product_name}")
            print(f"ID: {details['Product_ID']}")
            print(f"Price: {details['Price']}")
            print(f"Quantity: {details['Quantity']}")
            print(f"Taxable: {details['Taxable']}")
        print("-" * 30)
        if discount:
            print(f"Discount Applied: {discount}%")
        print(f"Total: Rs.{total}")
        print(f"Payment Method: {method}")
        if last4:
            print(f"Card: **** **** **** {last4}")
        print(f"Transaction ID: TXN{random.randint(10000, 99999)}")
        print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("Thank you for shopping with us! ❤️")
        print("-" * 30)

    @promo_codes
    def checkout(user_name=None, user_email=None, payment_method=None, total=None, discount=None):
        global card_number
        global cash_received
        global change
        while user_name is None:
            user_name = input("Enter your name: ").strip().title()
        while user_email is None:
            user_email = input("Enter your email: ").strip().title()
        while payment_method is None:
            payment_method = input(
                "Enter your payment method(1-Card, 2-Cash): ").strip().title()
        if payment_method not in ["1", "2"]:
            print("Invalid payment method. Please try again.")
            return
        if payment_method == "1":
            print("Please enter your card.")
            card_number = input("Card Number: ").strip()
            card_expiry = input("Card Expiry (MM/YY): ").strip()
            card_cvc = input("Card CVC: ").strip()
            while not (card_number.isdigit() and len(card_number) == 16) and card_number is None and card_expiry is None and card_cvc is None:
                print("Invalid card details. Please try again.")
                card_number = input("Card Number: ").strip()
                card_expiry = input("Card Expiry (MM/YY): ").strip()
                card_cvc = input("Card CVC: ").strip()
            print("Processing payment", end="")
            for _ in range(3):
                time.sleep(0.5)
                print(".", end="", flush=True)

            if random.choice([True, True, False]):  # mostly approve
                print("\n✅ Payment approved!")
                time.sleep(0.5)
                print_receipt(total, "Card", card_number[-4:], discount)
                return True
            else:
                print("\n❌ Payment declined. Try another card.")
                return False
        elif payment_method == "2":
            print(f"Transfer {total} to this bank account\nBank: Meezan Bank\nAccount Holder: Ahmed Khan\nAccount Number: 04291837465291\nIBAN: PK92MEEZ04291837465291.")
            cash_received = input("Enter the amount to transfer: ").strip()
            if cash_received.isdigit() and float(cash_received) >= total:
                cash_received = float(cash_received)
                print("Processing payment", end="")
                for _ in range(3):
                    time.sleep(0.5)
                    print(".", end="", flush=True)
                print("\n✅ Payment approved!")
                if cash_received == total:
                    change = 0
                    print(f"Change: {change}")
                    time.sleep(1)
                else:
                    change = cash_received - total
                    print(f"Change: {change}")
                    time.sleep(1)
                print_receipt(total, "Cash", None, discount)
                return True
            else:
                print("Insufficient amount. Please try again.")
                return False

    while True:
        print("---Checkout System---")
        print(f"---Cart Contents---")
        for product_name, details in cart_contents.items():
            print(f"Product Name: {product_name}")
            print(f"ID: {details['Product_ID']}")
            print(f"Price: {details['Price']}")
            print(f"Quantity: {details['Quantity']}")
            print(f"Taxable: {details['Taxable']}")
            print('-' * 10)
            time.sleep(0.5)
        print(
            f"Product Prices: {cart_total.get('Product Prices', 0)}\nTax: {cart_total.get('Tax', 0)}\nTotal: {cart_total.get('Total', 0)}")
        user_name = input("Enter your name: ").strip().title()
        user_email = input("Enter your email: ").strip()
        payment_method = input(
            "1-Pay through card\n2-Pay through cash\n").strip()
        payment_successful = checkout(
            user_name, user_email, payment_method, cart_total.get("Total", 0))
        if payment_successful:
            print("Checkout successful!")
            for product_name in cart_contents.keys():
                product_catalog[product_name]["quantity"] -= cart_contents[product_name]["Quantity"]
            with open(product_catalog_file_path, "w") as file:
                json.dump(product_catalog, file, indent=4, sort_keys=True)
            for product_name in product_catalog.keys():
                if product_catalog[product_name]["quantity"] <= 50:
                    product_catalog[product_name]["quantity"] = 500
                else:
                    pass
            if not os.path.exists("E-Commerce_Console_App/Order_History"):
                os.mkdir("E-Commerce_Console_App/Order_History")
            if not os.path.exists(f"E-Commerce_Console_App/Order_History/{user_data['ID']}_Order_History"):
                os.mkdir(
                    f"E-Commerce_Console_App/Order_History/{user_data['ID']}_Order_History")

            while True:
                try:
                    with open(f"E-Commerce_Console_App/Order_History/{user_data['ID']}_Order_History/{datetime.now().strftime('%d-%m-%Y %H-%M-%S')}_order.txt", "a") as order_file:
                        order_file.write(f"Receipt\n{'-' * 30}\n")
                        for product_name, details in cart_contents.items():
                            order_file.write(
                                f"Product Name: {product_name}\nID: {details['Product_ID']}\nPrice: {details['Price']}\nQuantity: {details['Quantity']}\nTaxable: {details['Taxable']}\n")
                        order_file.write(f"{'-' * 30}\n")
                        if discount:
                            order_file.write(
                                f"Discount Applied: {discount}%\n")
                        order_file.write(f"Total: Rs.{discounted_total}\n")
                        order_file.write(
                            f"Payment Method: {"Cash" if payment_method == "2" else "Card"}\n")
                        if payment_method == "1":
                            if card_number[-4:]:
                                order_file.write(
                                    f"Card: **** **** **** {card_number[-4:]}\n")
                        else:
                            order_file.write(
                                f"Money transferred: {cash_received}\n")
                            order_file.write(f"Change: {change}\n")
                        order_file.write(
                            f"Transaction ID: TXN{random.randint(10000, 99999)}\n")
                        order_file.write(f"User email: {user_email}\n")
                        order_file.write(
                            f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                        order_file.write("-" * 30)
                        break
                except (FileNotFoundError):
                    with open(f"E-Commerce_Console_App/Order_History/{user_data['ID']}_Order_History/{datetime.now().strftime('%d-%m-%Y %H-%M-%S')}_order.txt", "a") as order_file:
                        order_file.write("")
                        continue

            order_history_file_name = "E-Commerce_Console_App/order_history.csv"
            items_str = "; ".join(
                f"{name} x{details['Quantity']} product ID{details['Product_ID']}" for name, details in cart_contents.items())

            # Create a dictionary for the order
            payment_method = "Cash" if payment_method == "2" else "Card"
            order_data = {
                "user_id": user_data['ID'],
                "date": datetime.now().strftime("%Y-%m-%d %H-%M-%S"),
                "items": items_str,
                "total": str(discounted_total),
                "payment_method": payment_method
            }

            # Append to CSV
            file_exists = False
            try:
                with open(order_history_file_name, "r", newline="") as f:
                    # Check if it has data
                    file_exists = bool(f.read().strip())
            except FileNotFoundError:
                pass  # File doesn't exist yet

            with open(order_history_file_name, mode="a", newline="") as file:
                fieldnames = ["user_id", "date",
                              "items", "total", "payment_method"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)

                if not file_exists:  # Write header if file is empty/new
                    writer.writeheader()

                writer.writerow(order_data)

            with open(product_catalog_file_path, "w") as file:
                json.dump(product_catalog, file, indent=4, sort_keys=True)
            with open(cart_contents_file_path, "w") as file:
                json.dump({}, file)
            with open(cart_total_file_path, "w") as file:
                json.dump({}, file)
            print("Exiting checkout system")
            time.sleep(1)
            break
        else:
            print("Checkout failed. Please try again.")
            continue
