import product_catalog
import login_system
import user_profile
import cart
import order_history
import json
from datetime import datetime, timedelta
if __name__ == "__main__":
    login_successful, user_id, username = login_system.login_screen()
    if login_successful:
        user_profile_path = "E-Commerce_Console_App/user_profile.json"
        today = datetime.now().date()
        try:
            with open(user_profile_path, "r") as file:
                user_data = json.load(file)
                if not user_data:
                    print("No user profile found. Creating a new profile.")
                    user_data = {"username": username, "login_time": today.strftime(
                        "%Y-%m-%d"), "streak": 1}
                last_login = datetime.strptime(
                    user_data.get("login_time", ""), "%Y-%m-%d").date()
                streak = user_data.get("streak", 1)
        except (FileNotFoundError, json.JSONDecodeError, ValueError):
            last_login = None
            streak = 1

        if last_login is not None:
            if today == last_login:
                print(f"Welcome back! Your current streak is {streak}.")
            elif today == last_login + timedelta(days=1):
                streak += 1
                print(f"Streak increased! Your current streak is {streak}.")
            else:
                streak = 1
                print("Streak reset. Welcome back! Your current streak is 1.")
        else:
            print("Welcome! Starting your streak.")

        user_data = {
            "username": username,
            "ID": user_id,
            "login_time": today.strftime("%Y-%m-%d"),
            "streak": streak
        }

        with open(user_profile_path, "w") as file:
            json.dump(user_data, file, indent=4)

        try:
            with open(user_profile_path, "r") as file:
                user_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            print("Please login again.")

        while True:
            print("---E-Commerce Console App---")
            if user_data["ID"].startswith("U"):
                command = input(
                    "What do you want to view:\n1-Product Catalog\n2-Cart\n3-User Profile\n4-Exit\n").strip()
                if command == "1":
                    product_catalog.product_catalog()
                elif command == "2":
                    cart.cart()
                elif command == "3":
                    user_profile.user_profile()
                elif command == "4":
                    break
                else:
                    print("Please enter a valid command.")

            elif user_data["ID"].startswith("A"):
                command = input(
                    "What do you want to manage:\n1-Product Catalog\n2-Cart\n3-Order history\n4-User Profile\n5-Exit\n").strip()
                if command == "1":
                    product_catalog.product_catalog()
                elif command == "2":
                    cart.cart()
                elif command == "3":
                    order_history.order_history()
                elif command == "4":
                    user_profile.user_profile()
                elif command == "5":
                    break
                else:
                    print("Please enter a valid command.")
        print("You have exited the E-Commerce Console App.")
