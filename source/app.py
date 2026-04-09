def main_menu():
    """Main menu function"""
    print("0: Exit App")
    print("1: Products Menu")
    print("2: Orders Menu")
    choice = 0
    choice = int(input("Enter your choice: "))

    return(choice)

#Product List starting empty

products = []

#Pass parameter directly into function instead of leaving it empty as products is a global variable. 
#.lower() to turn the input lowercase for consistency argh!s
# if product not already in the list then add the product name into the list
# if already in list then display product name already exits

def products_menu(products):
    print("0 - Return to Main Menu")
    print("1 - Print Products List")
    print("2 - Create New Product")
    print("3 - Update Existing Product")
    print("4 - Delete Product")

    choice = int(input("Enter your choice: "))

    match choice:
        case 0:
            print("return to main menu")
        case 1:
            print("Print Products List")
            view_product(products)
        case 2:
            print("Create New Product")
            add_product(products)
        case 3:
            print("Update Existing Product")
        case 4:
            print("delete product")
        case _:
            print("Invalid choice")
                
def add_product(products):
    """Add product function"""
    product_name = input("Please enter product name: ").lower()
    if product_name not in products:
        products.append(product_name)
        print(f'{product_name} added to list')
    else:
        print("Product name already exists")
    
# Input product name and if it is in products then remove that product name from products. 
# If not in products display "not found"
#.lower() to ensure formatting is standard across. 

def delete_product(products):
    product_name = input('Enter product name to delete: ').lower()
    if product_name in products:
        products.remove(product_name)
        print(f'{product_name} has been deleted')
    else:
        print(f'{product_name} not found')

#If not in products = list empty. Can also say products == 0 
#then if list is not empty run for loop to display all product names in products

def view_product(products):
    """Function viewing products."""
    if not products:
        print('No products available')
    else:
        for product_name in products:
            print(f'{product_name} is available')

#First input product name and if that product is in the list then ask for updated product name
#Then find index of the product_name save it to index variable
#Then update that product index with the new updated product name
#if product name not found display product not found

def update_product(products):
    """Function updating product."""
    product_name = input("Enter product name to update: ").lower()
    if product_name in products:
        updated_product = input("Enter new product name: ").lower()
        index = products.index(product_name)
        products[index] = updated_product
        print(f"{product_name} has been updated to {updated_product}")
    else:
        print(f'{product_name} not found')

#Welcome message

print("Welcome to your cafe")

#User choice

print("Please choose one of the following options")

menu_choice = -1
product_list = []

while (menu_choice != 0):
    menu_choice = main_menu()

    #main menu
    #0 exit
    #1 Print Products Menu
    #2 Print Orders Menu
    
    print(f"menu_choice: {menu_choice}")
    match menu_choice:
        case 0:
            print("Exiting...")
        case 1:
            products_menu(product_list)
        case 2:
            orders_menu()   
        case _:                                             #This is case everything else
            print("Invalid menu choice")
