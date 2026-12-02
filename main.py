import sqlite3

DB_NAME = "shop.db"


# اتصال به پایگاه داده
def connect_db():
    return sqlite3.connect(DB_NAME)


# ساخت جدول محصولات
def create_table():
    with connect_db() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS Products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                quantity INTEGER NOT NULL
            )
        """)


# افزودن محصول
def add_product():
    print("\n--- Add Product ---")

    try:
        name = input("Product name: ").strip()
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))

        if not name or price < 0 or quantity < 0:
            print("Invalid information!")
            return

        with connect_db() as connection:
            connection.execute(
                "INSERT INTO Products (name, price, quantity) VALUES (?, ?, ?)",
                (name, price, quantity)
            )

        print("Product added successfully!")

    except ValueError:
        print("Please enter valid numbers.")


# نمایش محصولات
def show_products():
    print("\n--- Product List ---")

    with connect_db() as connection:
        products = connection.execute(
            "SELECT * FROM Products ORDER BY id"
        ).fetchall()

    if not products:
        print("No products found.")
        return

    print("-" * 55)
    print(f"{'ID':<8}{'Name':<20}{'Price':<15}{'Quantity':<10}")
    print("-" * 55)

    for product in products:
        print(
            f"{product[0]:<8}"
            f"{product[1]:<20}"
            f"{product[2]:<15.2f}"
            f"{product[3]:<10}"
        )

    print("-" * 55)


# جست‌وجوی محصول
def find_product():
    print("\n--- Search Product ---")

    try:
        product_id = int(input("Enter product ID: "))
    except ValueError:
        print("Invalid ID!")
        return

    with connect_db() as connection:
        product = connection.execute(
            "SELECT * FROM Products WHERE id = ?",
            (product_id,)
        ).fetchone()

    if product:
        print("Product found:")
        print("ID:", product[0])
        print("Name:", product[1])
        print("Price:", product[2])
        print("Quantity:", product[3])
    else:
        print("Product not found.")


# ویرایش محصول
def update_product():
    print("\n--- Update Product ---")

    try:
        product_id = int(input("Enter product ID: "))
    except ValueError:
        print("Invalid ID!")
        return

    with connect_db() as connection:
        product = connection.execute(
            "SELECT * FROM Products WHERE id = ?",
            (product_id,)
        ).fetchone()

        if not product:
            print("Product not found.")
            return

        print("Leave a field empty to keep its old value.")

        name = input(f"New name [{product[1]}]: ").strip()
        price_text = input(f"New price [{product[2]}]: ").strip()
        quantity_text = input(
            f"New quantity [{product[3]}]: "
        ).strip()

        try:
            name = name if name else product[1]
            price = float(price_text) if price_text else product[2]
            quantity = (
                int(quantity_text) if quantity_text else product[3]
            )

            if price < 0 or quantity < 0:
                print("Invalid values!")
                return

        except ValueError:
            print("Invalid price or quantity!")
            return

        connection.execute(
            """
            UPDATE Products
            SET name = ?, price = ?, quantity = ?
            WHERE id = ?
            """,
            (name, price, quantity, product_id)
        )

    print("Product updated successfully!")


# حذف محصول
def delete_product():
    print("\n--- Delete Product ---")

    try:
        product_id = int(input("Enter product ID: "))
    except ValueError:
        print("Invalid ID!")
        return
    with connect_db() as connection:
        product = connection.execute(
            "SELECT name FROM Products WHERE id = ?",
            (product_id,)
        ).fetchone()

        if not product:
            print("Product not found.")
            return

        confirm = input(
            f"Delete {product[0]}? (yes/no): "
        ).strip().lower()

        if confirm == "yes":
            connection.execute(
                "DELETE FROM Products WHERE id = ?",
                (product_id,)
            )
            print("Product deleted successfully!")
        else:
            print("Delete cancelled.")


# منوی برنامه
def show_menu():
    print("\n")
    print("=" * 42)
    print("       STORE MANAGEMENT SYSTEM")
    print("=" * 42)
    print("1. Add Product")
    print("2. Show All Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("0. Exit")
    print("=" * 42)


# تابع اصلی برنامه
def main():
    create_table()

    print("Welcome to Store Management System!")

    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_product()

        elif choice == "2":
            show_products()

        elif choice == "3":
            find_product()

        elif choice == "4":
            update_product()

        elif choice == "5":
            delete_product()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()