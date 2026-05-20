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
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT product_id, product_name, product_price, quantity
                FROM products
            """)
            rows = cur.fetchall()
            return [
                {
                    "id": row[0],
                    "product_name": row[1],
                    "product_price": row[2],
                    "quantity": row[3]
                }
                for row in rows
            ]
    except Exception as e:
        print(f"Error fetching products: {e}")
        return []


def insert_product(conn, name, price, quantity):
    # quantity is now required when creating a product
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO products (product_name, product_price, quantity) VALUES (%s, %s, %s)",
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
                """
                UPDATE products
                SET
                    product_name = %s,
                    product_price = %s,
                    quantity = %s
                WHERE product_id = %s
                """,
                (name, price, quantity, product_id)
            )
            conn.commit()
            print(f"Product {product_id} updated successfully.")
    except Exception as e:
        print(f"Error updating product: {e}")


def decrement_product_quantity(conn, product_id, amount):
#This function decrements the quantity of the selected product directly in DB.
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE products
                SET quantity = quantity - %s
                WHERE product_id = %s
                AND quantity >= %s
            """, (
                amount,
                product_id,
                amount
            ))
            if cur.rowcount == 0:
                raise Exception("Not enough stock available.")
    except Exception as e:
        print(f"Error decrementing quantity: {e}")
        raise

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

def get_all_orders(conn):
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    o.order_id,
                    o.customer_name,
                    o.customer_address,
                    o.customer_phone,
                    c.name AS courier_name,
                    os.status_name,
                    p.product_name AS product_name,
                    oi.quantity

                FROM orders o

                LEFT JOIN couriers c
                    ON o.courier_id = c.courier_id

                LEFT JOIN order_status os
                    ON o.status_id = os.status_id

                LEFT JOIN order_items oi
                    ON o.order_id = oi.order_id

                LEFT JOIN products p
                    ON oi.product_id = p.product_id

                ORDER BY o.order_id ASC
            """)
#This SQL schema is used to join all related order tables together so each order has:
#Customer information, courier, status of the order and the products ordered

            rows = cur.fetchall()
            orders = {}

#Dictionary used for grouping multiple products in the same order
            for row in rows:
                order_id = row[0]
                if order_id not in orders:
#This creates the order entry
                    orders[order_id] = {
                        "id": row[0],
                        "customer_name": row[1],
                        "customer_address": row[2],
                        "customer_phone": row[3],
                        "courier": row[4],
                        "status": row[5],
                        "products": []
                    }
#Adding each product that is linked to this order
                if row[6]:
                    product_display = f"{row[6]} x{row[7]}"
                    orders[order_id]["products"].append(product_display)
#Converting dictionary into a list for user's friendly interface
            return list(orders.values())

    except Exception as e:
        print(f"Error fetching orders: {e}")
        return []
    
def insert_order(conn,
                 customer_name,
                 customer_address,
                 customer_phone,
                 courier_id,
                 status_id):
    
#Inserting a new order into the orders table
#RETURNING order_id back to the user for confirmation
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO orders
                (
                    customer_name,
                    customer_address,
                    customer_phone,
                    courier_id,
                    status_id
                )
                VALUES (%s, %s, %s, %s, %s)
                RETURNING order_id
            """,
            (
                customer_name,
                customer_address,
                customer_phone,
                courier_id,
                status_id
            ))
            order_id = cur.fetchone()[0]
            return order_id
    except Exception as e:
        print(f"Error creating order: {e}")

def insert_order_item(conn, order_id, product_id, quantity):
    try:
        with conn.cursor() as cur:

#Links a product to an order, stores how many products were ordered in quantity
            cur.execute("""
                INSERT INTO order_items
                (
                    order_id,
                    product_id,
                    quantity
                )
                VALUES (%s, %s, %s)
            """,
            (
                order_id,
                product_id,
                quantity
            ))
    except Exception as e:
        print(f"Error adding order item: {e}")

def delete_order_in_db(conn, order_id):
    try:
        with conn.cursor() as cur:

#order_items must be deleted first, because they depend on the order_id foreign key
            cur.execute(
                "DELETE FROM order_items WHERE order_id=%s",
                (order_id,)
            )
#This deletes the whole order entry afterwards
            cur.execute(
                "DELETE FROM orders WHERE order_id=%s",
                (order_id,)
            )
            conn.commit()
    except Exception as e:
        print(f"Error deleting order: {e}")

def get_all_order_statuses(conn):
    try:
        with conn.cursor() as cur:

#This gets all hard-coded statuses available to the user and shows it
            cur.execute("""
                SELECT status_id, status_name
                FROM order_status
                ORDER BY status_id ASC
            """)
            rows = cur.fetchall()
            return [
                {
                    "id": row[0],
                    "name": row[1]
                }
                for row in rows
            ]
    except Exception as e:
        print(f"Error fetching order statuses: {e}")
        return []
    
def update_order_status(conn, order_id, status_id):
    try:
        with conn.cursor() as cur:

#The function lets user update status-only of the order
            cur.execute(
                """
                UPDATE orders
                SET status_id=%s
                WHERE order_id=%s
                """,
                (status_id, order_id)
            )

            conn.commit()
    except Exception as e:
        print(f"Error updating order status: {e}")

def update_order_customer_name(conn, order_id, customer_name):
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE orders
                SET customer_name = %s
                WHERE order_id = %s
            """, (customer_name, order_id))

            conn.commit()

    except Exception as e:
        print(f"Error updating customer name: {e}")

def update_order_customer_address(conn, order_id, customer_address):
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE orders
                SET customer_address = %s
                WHERE order_id = %s
            """, (customer_address, order_id))

            conn.commit()

    except Exception as e:
        print(f"Error updating customer address: {e}")

def update_order_customer_phone(conn, order_id, customer_phone):
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE orders
                SET customer_phone = %s
                WHERE order_id = %s
            """, (customer_phone, order_id))

            conn.commit()

    except Exception as e:
        print(f"Error updating customer phone: {e}")

def update_order_item_quantity(
    conn,
    order_id,
    product_id,
    quantity
):
    try:
        with conn.cursor() as cur:

            cur.execute("""
                UPDATE order_items
                SET quantity = %s
                WHERE order_id = %s
                AND product_id = %s
            """, (
                quantity,
                order_id,
                product_id
            ))

            conn.commit()

            return cur.rowcount > 0

    except Exception as e:
        print(f"Error updating order item quantity: {e}")
        return False
    
def order_item_exists(conn, order_id, product_id):
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT 1
                FROM order_items
                WHERE order_id = %s
                AND product_id = %s
            """, (
                order_id,
                product_id
            ))
            return cur.fetchone() is not None
    except Exception as e:
        print(f"Error checking order item: {e}")
        return False
    
def create_complete_order(
    conn,
    customer_name,
    customer_address,
    customer_phone,
    courier_id,
    basket
):
    try:
        order_id = insert_order(
            conn,
            customer_name,
            customer_address,
            customer_phone,
            courier_id,
            1
        )
        for item in basket:
            insert_order_item(
                conn,
                order_id,
                item["product_id"],
                item["quantity"]
            )
            decrement_product_quantity(
                conn,
                item["product_id"],
                item["quantity"]
            )
        conn.commit()
        return order_id

    except Exception as e:
        conn.rollback()
        print(f"Error creating complete order: {e}")

        return None