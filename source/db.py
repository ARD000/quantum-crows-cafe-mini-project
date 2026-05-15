import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )

def check_database():
    try:
        with get_connection() as conn:
            print("Connection successful!")
    except Exception as e:
        print(f"Connection failed: {e}")


# Products
# NOTE: quantity column was added to the products table - remember to run:
# ALTER TABLE products ADD COLUMN quantity INTEGER NOT NULL DEFAULT 0;

def get_all_products(conn):
    # updated to include quantity so the rest of the app can read stock levels
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT product_id, name, price, quantity FROM products")
            rows = cur.fetchall()
            return [{"id": row[0], "name": row[1], "price": row[2], "quantity": row[3]} for row in rows]
    except Exception as e:
        print(f"Error fetching products: {e}")
        return []


def insert_product(conn, name, price, quantity):
    # quantity is now required when creating a product
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)",
                (name, price, quantity)
            )
            conn.commit()
            print(f"{name} added successfully")
    except Exception as e:
        print(f"Error adding product {e}")

def update_product_in_db(conn, product_id, name, price, quantity):
    # quantity is now included alongside name and price when updating a product
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE products SET name=%s, price=%s, quantity=%s WHERE product_id=%s",
                (name, price, quantity, product_id)
            )
            conn.commit()
            print(f"Product {product_id} updated successfully.")
    except Exception as e:
        print(f"Error updating product: {e}")


def decrement_product_quantity(conn, product_id, amount):
    # called when a product is added to an order - reduces stock in the DB straight away
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE products SET quantity = quantity - %s WHERE product_id=%s",
                (amount, product_id)
            )
            conn.commit()
    except Exception as e:
        print(f"Error decrementing quantity: {e}")

def delete_product_in_db(conn, product_id):
    try:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM products WHERE product_id=%s",
                (product_id,)
            )
            conn.commit()
            print(f"Product {product_id} deleted successfully.")
    except Exception as e:
        print(f"Error deleting product: {e}")

#Couriers
def get_all_couriers(conn):
    try:
        with conn.cursor() as cur:
            #cur.execute("SELECT product_id, name, price FROM products")
            cur.execute("SELECT courier_id, name, phone FROM couriers ORDER BY courier_id ASC")
            rows = cur.fetchall()

            return [{"id" : row[0], "name" : row[1], "phone" : row[2]} for row in rows]
    except Exception as e: 
        print(f"Error fetching couriers: {e}")
        return []
    
def insert_courier(conn, name, phone):    
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO couriers (name, phone) VALUES (%s, %s)",
                (name, phone)
            )
            conn.commit()
            print(f"{name} added successfully")
    except Exception as e:
        print(f"Error adding product {e}")

def delete_courier_in_db(conn, courier_id):
    try:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM couriers WHERE courier_id=%s",
                (courier_id,)
            )
            conn.commit()
            print(f"Courier {courier_id} deleted successfully.")
    except Exception as e:
        print(f"Error deleting courier: {e}")

def update_courier_in_db(conn, courier_id, name, phone):
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE couriers SET name=%s, phone=%s WHERE courier_id=%s",
                (name, phone, courier_id)
            )
            conn.commit()
            print(f"Courier {courier_id} updated successfully.")
    except Exception as e:
        print(f"Error updating courier: {e}")
