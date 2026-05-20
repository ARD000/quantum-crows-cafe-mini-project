import db
#order_menu now takes conn as its first argument so we can hit the DB for stock checks
def order_menu(conn):
    """Order Menu"""
    menu_choice = -1
    while menu_choice != 0:

        print("0 - Return to Main Menu")
        print("1 - Print Order List")
        print("2 - Create New Order")
        print("3 - Update Existing Order Status")
        print("4 - Update Existing Order")
        print("5 - Delete Order")

        try:    
            menu_choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Enter a valid number.")
            continue

        match menu_choice:
            case 0:
                print("Return to Main Menu")
            case 1:
                print("View Orders")
                view_orders(conn)
            case 2:
                print("Create New Order")
                add_order(conn)
            case 3:
                print("Update Existing Order Status")
                update_existing_order_status(conn)
            case 4:
                print("Update Existing Order")
                update_existing_order(conn)
            case 5:
                print("Delete order")
                delete_order(conn)
            case _:
                print("Invalid choice")

# helper that does a live DB stock check before showing products to the user
# only products with quantity > 0 are shown - never see out of stock items
# also validates the requested quantity against what's actually available before returning

def _select_product_with_stock(conn):
    all_products = db.get_all_products(conn)
    available = [p for p in all_products if p['quantity'] > 0]

    if not available:
        print("No products are currently in stock.")
        return None, None

    for index, product in enumerate(available):
        print(f"{index + 1} - {product['name']} | £{product['price']:.2f}")

    while True:
        try:
            chosen = int(input("Select Product by Number From The List: "))
            if 1 <= chosen <= len(available):
                product = available[chosen - 1]
                break
            print(f"Please enter a number between 1 and {len(available)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    while True:
        try:
            qty = int(input(f"How many {product['name']}? (In stock: {product['quantity']}): "))
            if qty <= 0:
                print("Quantity must be at least 1.")
            elif qty > product['quantity']:
                # tells the user exactly how many are left instead of just rejecting
                print(f"Only {product['quantity']} available.")
            else:
                return product, qty
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def add_order(conn):
    couriers_list = db.get_all_couriers(conn)
    if not couriers_list:
        print("No couriers available.")
        return

    customer_name = input(
        "Enter customer name here: "
    ).title()
    customer_address = input(
        "Enter customer address here: "
    ).title()
    customer_phone = input(
        "Enter customer phone number here: "
    )
    for courier in couriers_list:
        print(
            f"{courier['id']} - "
            f"{courier['name']} "
            f"({courier['phone']})"
        )

    courier_id = None
    while courier_id is None:
        try:
            selected = int(
                input("Select courier ID: ")
            )
            if any(
                c["id"] == selected
                for c in couriers_list
            ):
                courier_id = selected
            else:
                print("Invalid courier ID.")
        except ValueError:
            print("Enter a number.")

    basket = []
    adding_products = True
    while adding_products:
        product, qty = _select_product_with_stock(conn)
        if product is None or qty is None:
            break
        basket.append({
            "product_id": product["id"],
            "quantity": qty
        })
        while True:
            another = input(
                "Add another product? y/n: "
            ).lower()
            match another:
                case "y":
                    break
                case "n":
                    adding_products = False
                    break
                case _:
                    print(
                        "Invalid input. "
                        "Choose Y or N."
                    )
    if not basket:
        print("No products added. Order cancelled.")
        return

    order_id = db.create_complete_order(
        conn,
        customer_name,
        customer_address,
        customer_phone,
        courier_id,
        basket
    )
    if order_id:
        print(
            f"Order successfully added. "
            f"Order ID: {order_id}"
        )
    else:
        print("Order creation failed.")


def view_orders(conn):
    orders = db.get_all_orders(conn)
#This fetches all orders, including its products and status

    if not orders:
        print("There is nothing here yet.")
        return
#Displays the entire order to the user, in readable format
    for i, order in enumerate(orders):
        print(f"Order ID: {order['id']}")
        print(f"Products: {order['products']}")
        print(f"Customer name: {order['customer_name']}")
        print(f"Customer address: {order['customer_address']}")
        print(f"Customer phone is: {order['customer_phone']}")
        print(f"Status of this order is: {order['status']}")
        print(f"Your courier is: {order['courier']}")
        print("-" * 20)

def delete_order(conn): #added deleted orders
#Gets all existing orders fromm the database
    orders = db.get_all_orders(conn)

    if not orders:
        print("No orders to delete.")
        return
#Shows the orders that are available and can be deleted
    for order in orders:
        print(f"{order['id']} - {order['customer_name']} ({order['status']})")

    try:
        order_id = int(input("Enter the order ID to delete: "))

    except ValueError:
        print("Invalid input. Input an order ID to delete.")
        return
    
    selected_order = None
#This is safety net validation that assures an order exists, before its deleted
    for order in orders:
        if order['id'] == order_id:
            selected_order = order
            break
    if not selected_order:
        print("Invalid selection.")
        return
#This deletes both order_items and the order's record as a whole
    db.delete_order_in_db(conn, order_id)

    print(f"Order for {selected_order['customer_name']} has been deleted.")

def update_existing_order_status(conn):
#This is getting all existing orders that can be updated
    orders = db.get_all_orders(conn)
    if not orders:
        print("No orders available.")
        return
#Shows the orders it just fetched to the user
    for order in orders:
        print(f"{order['id']} - {order['customer_name']} ({order['status']})")

    try:
        order_id = int(input("Enter the order ID to update: "))

    except ValueError:
        print("Invalid input. Input order ID to update.")
        return
    
    selected_order = None
#Validating selected order ID, if it exists
    for order in orders:
        if order['id'] == order_id:
            selected_order = order
            break
    if not selected_order:
        print("Invalid order ID.")
        return
    
    print(
        f"Current status of order for "
        f"{selected_order['customer_name']} "
        f"is: {selected_order['status']}"
    )
#Imports all available statuses from database
    statuses = db.get_all_order_statuses(conn)
    print("Choose this order's status: ")
#And displays it to the user
    for status in statuses:
        print(f"{status['id']} - {status['name']}")

    try:
        status_id = int(input("Enter new status ID: "))
    except ValueError:
        print("Invalid input. Enter status ID.")
        return
    
    selected_status = None

    for status in statuses: 
        if status['id'] == status_id:
            selected_status = status
            break
#Validating function again, to check if such status ID exists
    if not selected_status:
        print("Invalid status ID.")
        return
#This actually updates the order status in the database
    db.update_order_status(conn, order_id, status_id)

    print(f"Order status updated to {selected_status['name']}")

def update_existing_order(conn):
    orders = db.get_all_orders(conn)

    if not orders:
        print("No orders available.")
        return
    print("Existing Orders:")

    for order in orders:
        print(f"{order['id']} - {order['customer_name']}")
    try:
        order_id = int(input("Enter order ID to update: "))
    except ValueError:
        print("Invalid input.")
        return

    selected_order = None

    for order in orders:
        if order["id"] == order_id:
            selected_order = order
            break
    if not selected_order:
        print("Invalid order ID.")
        return

    print("What would you like to update?")
    print("1 - Customer name")
    print("2 - Customer address")
    print("3 - Customer phone")
    print("4 - Products ordered")
    print("5 - Quantity of products ordered")
    try:
        choice = int(input("Select option (1-5): "))
    except ValueError:
        print("Invalid input.")
        return
    try:
        match choice:
            case 1:
                new_value = input("Enter new customer name: ").title()
                if not new_value:
                    print("Customer name cannot be empty.")
                    return
                db.update_order_customer_name(conn, order_id, new_value)
                print("Customer name updated successfully.")

            case 2:
                new_value = input("Enter new customer address: ").title()
                if not new_value:
                    print("Customer address cannot be empty.")
                    return
                db.update_order_customer_address(conn, order_id, new_value)
                print("Customer address updated successfully.")

            case 3:
                new_value = input("Enter new customer phone: ").strip()
                if not new_value:
                    print("Customer phone cannot be empty.")
                    return
                db.update_order_customer_phone(conn, order_id, new_value)
                print("Customer phone updated successfully.")

            case 4:
                print("Available products:")
                products = db.get_all_products(conn)

                if not products:
                    print("No products available.")
                    return
                for index, product in enumerate(products, start=1):
                    print(f"{index} - {product['name']} (Stock: {product['quantity']})")
                try:
                    chosen = int(input("Select product by number: "))
                except ValueError:
                    print("Invalid input.")
                    return
                if chosen < 1 or chosen > len(products):
                    print("Invalid selection.")
                    return

                selected_product = products[chosen - 1]
                product_id = selected_product["id"]

                try:
                    quantity = int(input("Enter quantity: "))
                except ValueError:
                    print("Invalid quantity.")
                    return
                if quantity <= 0:
                    print("Quantity must be greater than 0.")
                    return
                if quantity > selected_product["quantity"]:
                    print(f"Only {selected_product['quantity']} in stock.")
                    return

                existing = db.order_item_exists(conn, order_id, product_id)

                if existing:
                    db.update_order_item_quantity(conn, order_id, product_id, quantity)
                    db.decrement_product_quantity(conn, product_id, quantity)
                    conn.commit()
                    print("Product quantity updated successfully.")
                else:
                    db.insert_order_item(conn, order_id, product_id, quantity)
                    db.decrement_product_quantity(conn, product_id, quantity)
                    conn.commit()
                    print("Product added to order successfully.")

            case 5:
                print("Current products:")
                products = db.get_all_products(conn)
                product_map = []

                for index, product_string in enumerate(selected_order["products"], start=1):
                    print(f"{index}. {product_string}")
                    product_name = product_string.rsplit(" x", 1)[0]
                    for product in products:
                        if product["name"] == product_name:
                            product_map.append(product)
                            break

                user_input = input("Select product by number: ")
                if not user_input.isdigit():
                    print("Invalid input.")
                    return

                chosen = int(user_input)
                if chosen < 1 or chosen > len(product_map):
                    print("Invalid selection.")
                    return

                selected_product = product_map[chosen - 1]
                product_id = selected_product["id"]
                new_qty_input = input("Enter new quantity: ")

                if not new_qty_input.isdigit():
                    print("Invalid input.")
                    return

                new_qty = int(new_qty_input)
                if new_qty <= 0:
                    print("Quantity must be greater than 0.")
                    return
                if new_qty > selected_product["quantity"]:
                    print(f"Only {selected_product['quantity']} in stock.")
                    return
                updated = db.update_order_item_quantity(
                    conn,
                    order_id,
                    product_id,
                    new_qty
                )
                if not updated:
                    print("That product is not part of this order.")
                    return
                db.decrement_product_quantity(conn, product_id, new_qty)
                conn.commit()
                print("Order quantity updated successfully.")

            case _:
                print("Invalid choice.")
    except Exception as e:
        print(f"Update failed: {e}")