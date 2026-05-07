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

        menu_choice = int(input("Enter your choice: "))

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
                            
def add_product(products):
    product_name = input("Please enter product name: ").lower()
    product_price = float(input("Please enter a price of this product: "))

    if any(p["name"] == product_name for p in products):
        print("This product already exist.")
        return
    
    product = {
        "name": product_name,
        "price": product_price
    }

    products.append(product)
    print(f"{product_name} added to the list.")

    
# Input product name and its price, check by product name, if product already exists in the list. If it doesn't, add it as new. 
# If the new added product is already in the list, notify user it already exists.
#.lower() to ensure formatting is standard across.

def delete_product(products):
    if not products:
        print("There are no products to delete.")
        return
    
    view_products(products)

    try:
        index = int(input("Enter the number of product you want to delete: "))
        product = products[index]
    except (ValueError, IndexError):
        print("Invalid input. Please enter a valid product number.")
        return
    
    while True:
        confirm = input(
            f"Are you sure you want to delete {index}. {product["name"]}? y/n"
        ).lower()

        match confirm:
            case "y":
                removed = products.pop(index)
                print(f"{removed["name"]} has been deleted.")
                break

            case "n":
                print("Delete product cancelled. No product has been deleted.")
                break
            
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")


#This function handles deleting products, handles wrong inputs and asks for confirmation with deleting.

def view_products(products):
    if not products:
        print('No products available')
    else:
        for index, product in enumerate(products):
            print(f"{index} - Name: {product["name"]}, Price: {product["price"]}")

#First input product name and if that product is in the list then ask for updated product name
#Then find index of the product_name save it to index variable
#Then update that product index with the new updated product name
#if product name not found display product not found

def update_product(products):
    if not products:
        print("There are no products to update")

    view_products(products)

    try:
        index = int(input("Enter the number of a product you want to update: "))
        product = products[index] 
    except (ValueError, IndexError):
        print("Please enter a valid product number.")
        return
    
    while True:
        name_choice = input("Do you want to change the name? y/n").lower()

        match name_choice:
            case "y":
                new_name = input("Enter new product name: ")
                product["name"] = new_name
                print("Name updated.")
                break

            case "n": 
                while True:
                    price_choice = input("Do you want to change the price? y/n").lower()

                    match price_choice:
                        case "y":
                            try:
                                new_price = float(input("Enter new product price: "))
                                product["price"] = new_price
                                print("Price updated.")
                            except ValueError:
                                print("Invalid price entered. Price not updated")
                            break
                        case "n": 
                            print("No changes made.")
                            break
                        case _:
                            print("Invalid input. Press Y for Yes, or N for No.")
                break
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")

    print("Changes have been made.")

