def order_history():
    import os
    from datetime import datetime
    import time
    import csv
    import json

    user_profile_file_path = "E-Commerce_Console_App/user_profile.json"
    login_details_file_path = "E-Commerce_Console_App/login_details.json"
    try:
        with open(user_profile_file_path, "r") as file:
            user_data = json.load(file)
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        print("Please login again.")
        return
    try:
        with open(login_details_file_path, "r") as file:
            login_data = json.load(file)
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        print("Please login again.")
        return

    if not os.path.exists("E-Commerce_Console_App/Order_History"):
        print("Order history doesn't exist.")
        return

    order_history_file_path = "E-Commerce_Console_App/order_history.csv"
    file_exists = False
    try:
        with open(order_history_file_path, "r", newline="") as f:
            file_exists = bool(f.read().strip())
    except FileNotFoundError:
        print("Order history doesn't exist.")
        return
    if file_exists == False:
        print("Order history doesn't exist.")
        return
    while True:
        command = input("1- View all users' short order history\n2- View all orders on a specific date\n3- View one user's order history (dates only)\n4- View one user's full order (by date)\n5- View today's orders\n6- View most recent order\n7- Exit\n").strip()
        if command == "1":
            with open(order_history_file_path, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    print(f"{row}\n")
                    time.sleep(0.5)
        elif command == "2":
            entered_date = input("Enter the date(DD-MM-YYYY): ").strip()
            entered_date_formated = datetime.strptime(
                entered_date, "%d-%m-%Y").date()
            with open(order_history_file_path, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    csv_datetime = datetime.strptime(
                        row["date"], "%Y-%m-%d %H-%M-%S")
                    csv_date = csv_datetime.date()
                    if csv_date == entered_date_formated:
                        print(row)
                        time.sleep(0.5)
        elif command == "3":
            user_id = input("Enter user id to view: ").strip()
            if not (user_id in login_data.keys()):
                print("User doesnt exist.")
                continue
            if not os.path.exists(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History"):
                print("User has no order history")
                continue
            if not os.listdir(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History"):
                print("User has no order history")
                continue
            for filename in os.listdir(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History"):
                if os.path.isfile(os.path.join(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History", filename)):
                    print(filename)
        elif command == "4":
            user_id = input("Enter user id to view: ").strip()
            if not (user_id in login_data.keys()):
                print("User doesnt exist.")
                continue
            if not os.path.exists(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History"):
                print("User has no order history")
                continue
            if not os.listdir(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History"):
                print("User has no order history")
                continue
            entered_date = input(
                "Enter the date to view order of(DD-MM-YYYY): ").strip()
            entered_date_formated = datetime.strptime(
                entered_date, "%d-%m-%Y").date()
            file_list = []
            file_found = False
            for filename in os.listdir(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History"):
                file_list.append(filename)
            for file in file_list:
                if entered_date_formated == datetime.strptime(file[0:19], "%d-%m-%Y %H-%M-%S").date():
                    file_found = True
                    order_file = file
            if file_found:
                try:
                    with open(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History/{order_file}", "r") as file:
                        order = file.read()
                except (FileNotFoundError):
                    print("File is empty.")
                    continue
                print(order)
            else:
                print("Order not found.")
        elif command == "5":
            today = datetime.now().date()
            today_orders_user_IDs = []
            with open(order_history_file_path, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    csv_datetime = datetime.strptime(
                        row["date"], "%Y-%m-%d %H-%M-%S")
                    csv_date = csv_datetime.date()
                    if csv_date == today:
                        today_orders_user_IDs.append(row["user_id"])
            file_list = []
            for user_id in today_orders_user_IDs:
                for filename in os.listdir(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History"):
                    file_list.append(filename)
                for file in file_list:
                    if today == datetime.strptime(file[0:19], "%d-%m-%Y %H-%M-%S").date():
                        order_file = file
                try:
                    with open(f"E-Commerce_Console_App/Order_History/{user_id}_Order_History/{order_file}", "r") as file:
                        order = file.read()
                        print(order)
                        time.sleep(0.5)
                except (FileNotFoundError):
                    print("File not found.")
        elif command == "6":
            with open(order_history_file_path, newline="") as csvfile:
                reader = list(csv.DictReader(csvfile))
                if reader:
                    last_order = reader[-1]
                    order_id = last_order.get("user_id")
                    order_datetime = last_order.get("date")
                else:
                    print("No orders found.")
            formatted_order_datetime = datetime.strptime(
                order_datetime, "%Y-%m-%d %H-%M-%S")
            formatted_order_datetime_string = datetime.strftime(
                formatted_order_datetime, "%d-%m-%Y %H-%M-%S")
            try:
                with open(f"E-Commerce_Console_App/Order_History/{order_id}_Order_History/{formatted_order_datetime_string}_order.txt", "r") as file:
                    order = file.read()
            except (FileNotFoundError):
                print("File not found.")
                continue
            print("Here is the order: ")
            time.sleep(0.3)
            print(order)
        elif command == "7":
            break
        else:
            print("Invalid command.")
            continue
    print("Exiting Order history...")
    time.sleep(1)
