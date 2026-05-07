#Pass parameter directly into function instead of leaving it empty as products is a global variable. 
#.lower() to turn the input lowercase for consistency argh!s
# if product not already in the list then add the product name into the list
# if already in list then display product name already exits

def products_menu(products):
    menu_choice = -1
    while menu_choice != 0:
        
        print("0 - Return to Main Menu")
        print("1 - Print Products List")
        print("2 - Create New Product")
        print("3 - Update Existing Product")
        print("4 - Delete Product")

        try:
            menu_choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        match menu_choice:
            case 0:
                print("Return to Main Menu")
            case 1:
                print("View Products List")
                view_products(products)
            case 2:
                print("Create New Product")
                add_product(products)
            case 3:
                print("Update Existing Product")
                update_product(products)
            case 4:
                print("Delete Product")
                delete_product(products)
            case _:
                print("Invalid Choice")


##The function below automatically assigns an ID value to each new product, 
#In order to make each product locatable, especially in csv file, without relaying on indexing

def get_next_id(products):
    ids = []
    for p in products:
        try:
            ids.append(int(p["id"]))
        except (ValueError, KeyError):
            continue
    return max(ids) + 1 if ids else 1


##This is an updated version of a funtion that adds products as dictionaries, instead of strings
def add_product(products):

    product_name = input("Please enter product name: ").strip().lower()

    if not product_name.strip():
        print("Product name cannot be empty.")
        return

    if any(p["name"] == product_name for p in products):
        print("This product already exist.")
        return
    
    while True:
        try:
            product_price = float(input("Please enter a price of this product: "))
            break
        except ValueError:
            print("Invalid price. Please enter a numeric value (e.g. 3.99).")
        
    product = {
        'id': get_next_id(products),
        'name': product_name,
        'price': product_price
    }

    products.append(product)
    print(f"{product_name} added with ID {product['id']}.")

    
# Input product name and its price, check by product name, if product already exists in the list. If it doesn't, add it as new. 
# If the new added product is already in the list, notify user it already exists.
#.lower() to ensure formatting is standard across.

def delete_product(products):
    if not products:
        print("There are no products to delete.")
        return
    
    view_products(products)
    product_id = input("Enter product ID to delete: ")
    product = next((p for p in products if str(p['id']) == product_id), None)

    if not product:
        print("Product not found.")
        return
    
    while True:
        confirm = input(
            f"Are you sure you want to delete {product['name']}? y/n"
        ).lower()

        match confirm:
            case "y":
                products.remove(product)
                print(f"{product['name']} has been deleted.")
                break

            case "n":
                print("Delete product cancelled. No product has been deleted.")
                break
            
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")


#This function handles deleting products, handles wrong inputs and asks for confirmation with deleting.

def view_products(products):
    if not products:
        print("No products available.")
        return
    for product in products:
        print(f"ID: {product['id']} | Name: {product['name']} | Price: {product['price']}")

#The function above allows the user to view the product in a dictionary format.

def update_product(products):
    if not products:
        print("There are no products to update")
        return

    view_products(products)

    product_id = input("Enter product ID to update: ")

    product = next((p for p in products if str(p['id']) == product_id), None)

    if not product: 
        print("Product not found.")
        return
    
    while True:
        name_choice = input("Do you want to change the name? y/n").lower()

        match name_choice:
            case "y":
                new_name = input("Enter new product name: ").strip().lower()
                if not new_name:
                    print("New product name can not be empty.")
                elif any(
                    p['name'] == new_name and p['id'] != product['id']
                    for p in products
                ):
                    print("A product with this name already exists.")
                else:
                    product['name'] = new_name
                    print("Name updated.")
                    break

            case "n": 
                print("Name not changed.")
                break

            case _:
                print("Invalid input. Press Y for Yes, or N for No.")

    while True:
        price_choice = input("Do you want to change the price? y/n").lower()

        match price_choice:
            case "y":
                while True:
                    try:
                        new_price = float(input("Enter new product price: "))
                        if new_price < 0:
                            print("Price can not be negative.")
                            continue
                        product['price'] = new_price
                        print("Price updated.")
                        break

                    except ValueError:
                        print("Invalid price entered. Price not updated")
                break
                
            case "n": 
                print("Price not changed.")
                break
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")

    print("Changes have been made.")

#The function above handles updating name and price of a product, asking user which
#value should be updated; it let's user choose, update the value 
#It prevents programme from crashing, in case the user inputs anything that isn't expected.