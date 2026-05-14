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
        
    
    
#Products 
def get_all_products(conn):
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT product_id, name, price FROM products")
            rows = cur.fetchall()
            return [{"id" : row[0], "name" : row[1], "price" : row[2]} for row in rows]
    except Exception as e: 
        print(f"Error fetching products: {e}")
        return []
    
def insert_product(conn, name, price):
    try:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO products (name, price) VALUES (%s, %s)", (name, price))
            conn.commit()
            print(f"{name} added successfully")
    except Exception as e:
        print(f"Error adding product {e}")
        
def update_product_in_db(conn, product_id, name, price):
    try:
        with conn.cursor() as cur:                                          
            cur.execute(
                "UPDATE products SET name=%s, price=%s WHERE product_id=%s",       
                (name, price, product_id)                                   
            )
            conn.commit()                                                   
            print(f"Product {product_id} updated successfully.")
    except Exception as e:
        print(f"Error updating product: {e}")
        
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
            cur.execute("SELECT courier_id, name, phone FROM couriers")
            rows = cur.fetchall()

            return [{"id" : row[0], "name" : row[1], "phone" : row[2]} for row in rows]
    except Exception as e: 
        print(f"Error fetching couriers: {e}")
        return []
