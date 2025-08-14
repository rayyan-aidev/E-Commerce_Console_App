# 🛒 E-Commerce Console App  

A modular, beginner-friendly **Command-Line Interface (CLI) E-Commerce platform** that allows users to browse products, manage carts, checkout, and track login streaks — all from the terminal! Includes secure login for both users and admins, product catalog management, and basic order handling.  

---

## 🚀 Features  

- 🔐 **Secure Login System**  
  - Hashed passwords using `bcrypt`  
  - One-time password display only (no plain text storage)  
  - Forgot password support  
  - Random or custom username/password options  
  - Separate **User** and **Admin** accounts with unique IDs  
  - Admin login protected with secret code  

- 📅 **Streak Tracker**  
  - Motivates daily usage  
  - Tracks login streaks with reset mechanism  

- 🛍 **Product Catalog**  
  - View available products with details  
  - Admins can manage the product catalog  

- 🛒 **Cart Management**  
  - Add, remove, and view products in cart  
  - Automatic price calculation  
  - Tax handling for taxable items  

- 📦 **Checkout System**  
  - Finalizes purchases and generates order details  

- 📜 **Order History** (Admin only)  
  - View past orders for management and review  

- 👤 **User Profile Manager**  
  - View and update basic user profile information  

---

## 🗂️ Project Structure  

E-Commerce_Console_App/
│
├── main.py # Main CLI entry point
├── login_system.py # Secure login and user management
├── cart.py # Cart functionality and checkout access
├── product_catalog.py # Product browsing and management
├── order_history.py # Admin order history viewing
├── user_profile.py # User profile display/editing
├── login_details.json # Stores hashed login credentials
├── user_profile.json # Stores login streak and user info
├── product_catalog.json # Product data storage
├── Carts/ # Folder for storing individual user cart data
└── README.md # Project documentation

---


---

## 🛠️ Technologies Used  

- **Python 3.13.5**  
- Built-in modules:  
  - `json`, `os`, `datetime`, `time`, `random`  
- External modules:  
  - `bcrypt` (password hashing)  
  - `python-dotenv` (environment variable handling for admin code)  
- File-based data persistence (JSON storage)  

---

## 🧑‍🏫 How It Works  

1. **Run** `main.py`  
2. **Login or Sign Up** as a User or Admin  
3. The app checks your login streak and welcomes you  
4. Users can:  
   - View Product Catalog  
   - Manage Cart & Checkout  
   - View User Profile  
5. Admins can:  
   - Manage Product Catalog  
   - View Carts & Order History  
   - Manage User Profiles  

---

## 🧪 Security Features  

- **Hashed passwords only** (`bcrypt`)  
- **One-time password visibility** (never stored in plain text)  
- Admin accounts protected with environment-stored secret code  
- Password reset option with identity verification  
- Separate IDs for Users (`Uxxxx`) and Admins (`Axxxx`)  

---

## 📌 Requirements  

- Python 3.7 or above  
- Install dependencies:  

```bash
pip install bcrypt python-dotenv
```

---

## 🧰 Setup Instructions
```bash
git clone https://github.com/yourusername/ecommerce-console-app.git
cd ecommerce-console-app
python main.py
```

---

## 📄 License
**This project is licensed under the MIT License. See *LICENSE* for details.**

---

## 🙌 Credits
Developed by Rayyan Aqeel

---

## 🌟 Show Your Support
If you like this project:
- ⭐ Star the repo
- 🐛 Report bugs
- ✅ Suggest features
- 🔗 Share it!
