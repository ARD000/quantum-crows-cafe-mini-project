from file_handler import (
    save_product_file,
    save_couriers_file,
    save_order_file
)
import db
#This function allows the user to create a local .csv copy of the data in the database.

def export_all_data(conn):

    products = db.get_all_products(conn)
    couriers = db.get_all_couriers(conn)
    orders = db.get_all_orders(conn)

    save_product_file("products.csv", products)
    save_couriers_file("couriers.csv", couriers)
    save_order_file("orders.csv", orders)

    print("All data exported.")