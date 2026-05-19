import db

def products_menu(conn):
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
                view_products(conn)
            case 2:
                add_product(conn)
            case 3:
                update_product(conn)
            case 4:
                delete_product(conn)
            case _:
                print("Invalid Choice")


def select_product(conn):
    view_products(conn)
    product_id = input("Enter product ID: ").strip()
    products = db.get_all_products(conn)
    for p in products:
        if str(p['id']) == product_id:
            return p
    print("Product not found.")
    return None


def view_products(conn):
    products = db.get_all_products(conn)
    if not products:
        print("No products available.")
        return
    # quantity is now shown alongside id, name, and price
    for product in products:
        print(f"ID: {product['id']} | Name: {product['product_name']} | Price: £{product['product_price']:.2f} | Quantity: {product['quantity']}")


def add_product(conn):
    product_name = input("Please enter product name: ").strip().lower()

    if not product_name:
        print("Product name cannot be empty.")
        return

    existing = db.get_all_products(conn)
    for p in existing:
        if p['product_name'] == product_name:
            print("This product already exists.")
            return

    while True:
        try:
            product_price = float(input("Please enter a price for this product: "))
            if product_price < 0:
                print("Product price cannot be less than 0.")
                continue
            break
        except ValueError:
            print("Invalid price. Please enter a numeric value (e.g. 3.99).")

    # added quantity prompt - staff need to set initial stock when creating a product
    while True:
        try:
            product_quantity = int(input("Please enter the initial quantity: "))
            if product_quantity < 0:
                print("Quantity cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid quantity. Please enter a whole number.")

    db.insert_product(conn, product_name, product_price, product_quantity)


def get_new_name(conn, current_name, product_id):
    while True:
        name_choice = input("Do you want to change the name? y/n ").lower()
        match name_choice:
            case "y":
                new_name = input("Enter new product name: ").strip().lower()
                if not new_name:
                    print("Name cannot be empty.")
                else:
                    products = db.get_all_products(conn)
                    name_taken = False
                    for p in products:
                        if p['name'] == new_name and str(p['id']) != product_id:
                            name_taken = True
                            break
                    if name_taken:
                        print("A product with this name already exists.")
                    else:
                        return new_name
            case "n":
                return current_name
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")


def get_new_price(current_price):
    while True:
        price_choice = input("Do you want to change the price? y/n ").lower()
        match price_choice:
            case "y":
                while True:
                    try:
                        new_price = float(input("Enter new product price: "))
                        if new_price < 0:
                            print("Price cannot be negative.")
                            continue
                        return new_price
                    except ValueError:
                        print("Invalid price. Please enter a numeric value.")
            case "n":
                return current_price
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")


# added alongside get_new_name and get_new_price so updating a product covers all three fields
def get_new_quantity(current_quantity):
    while True:
        qty_choice = input("Do you want to change the quantity? y/n ").lower()
        match qty_choice:
            case "y":
                while True:
                    try:
                        new_qty = int(input("Enter new quantity: "))
                        if new_qty < 0:
                            print("Quantity cannot be negative.")
                            continue
                        return new_qty
                    except ValueError:
                        print("Invalid quantity. Please enter a whole number.")
            case "n":
                return current_quantity
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")


def update_product(conn):
    product = select_product(conn)
    if not product:
        return

    product_id = str(product['id'])
    new_name = get_new_name(conn, product['product_name'], product_id)
    new_price = get_new_price(product['product_price'])
    # quantity update is now part of the standard update flow, no separate menu option needed
    new_quantity = get_new_quantity(product['quantity'])

    db.update_product_in_db(conn, product_id, new_name, new_price, new_quantity)


def delete_product(conn):
    product = select_product(conn)
    if not product:
        return

    while True:
        confirm = input(f"Are you sure you want to delete {product['product_name']}? y/n ").lower()
        match confirm:
            case "y":
                db.delete_product_in_db(conn, product['product_id'])
                break
            case "n":
                print("Delete cancelled.")
                break
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")