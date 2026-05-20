import orders
import products
import couriers
import file_handler
import os
from pathlib import Path
import db
import export

def main_menu():
    """Main menu function"""
    print("0: Exit App")
    print("1: Products Menu")
    print("2: Orders Menu")
    print("3: Couriers Menu")
    print("4: Export Data to a CSV file")
    try:
        return int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return -1

#Welcome message
print("Welcome to your cafe")

conn = db.get_connection()
print("Database connected successfully!")

#User choice
print("Please choose one of the following options")

menu_choice = -1
order_list = []
# product_list = []

#print("CWD:", os.getcwd())

#test = products_file_path = Path(__file__).resolve()
#print(test)
#file_path = "../data/products.txt"
#I wanted to use the above. This will depend on where you run app.py from, so I needed to do "cd quantum-crows-cafe-mini-project/source/" before running for this to work. 
#The below line is better since it will always find the project root directory
# products_file_path = Path(__file__).resolve().parent.parent / "data" / "products.csv"
#orders_file_path = Path(__file__).resolve().parent.parent / "data" / "orders.csv"
#courier_file_path = Path(__file__).resolve().parent.parent / "data" / "couriers.csv"


#product_list = file_handler.open_product_file(products_file_path)
#courier_list = file_handler.open_courier_file(courier_file_path)
#order_list = file_handler.open_order_file(orders_file_path)

#print("loaded files")

while (menu_choice != 0):
    menu_choice = main_menu()
    
    print(f"menu_choice: {menu_choice}")
    match menu_choice:
        case 0:
            print("Exiting...")
        case 1:
            products.products_menu(conn)
        case 2:
            orders.order_menu(conn)
        case 3:
            couriers.couriers_menu(conn)
        case 4:
            export.export_all_data(conn)
        case _:                                             
            print("Invalid menu choice")

# file_handler.save_product_file(products_file_path, product_list)
#file_handler.save_couriers_file(courier_file_path, courier_list)
#file_handler.save_order_file(orders_file_path, order_list)
