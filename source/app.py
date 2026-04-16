import orders
import products
import file_handler


def main_menu():
    """Main menu function"""
    print("0: Exit App")
    print("1: Products Menu")
    print("2: Orders Menu")
    return int(input("Enter your choice: "))

#Welcome message
print("Welcome to your cafe")

#User choice
print("Please choose one of the following options")

menu_choice = -1
product_list = []
order_list = []

product_list = file_handler.open_product_file('..\data\products.txt')

while (menu_choice != 0):
    menu_choice = main_menu()
    
    print(f"menu_choice: {menu_choice}")
    match menu_choice:
        case 0:
            print("Exiting...")
        case 1:
            products.products_menu(product_list)
        case 2:
            orders.order_menu(order_list, product_list)
        case _:                                             
            print("Invalid menu choice")

