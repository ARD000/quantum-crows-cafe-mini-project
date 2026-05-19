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
        print(f"{index + 1} - {product['product_name']} | £{product['product_price']:.2f}")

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
            qty = int(input(f"How many {product['product_name']}? (In stock: {product['quantity']}): "))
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
#This code collects customer details from the user for the new order
    customer_name = input("Enter customer name here: ").title()
    customer_address = input("Enter customer address here: ").title()
    customer_phone = input("Enter customer phone number here: ")
    couriers_list = db.get_all_couriers(conn)
#The last line gets all available couriers from the database
    if not couriers_list:
        print("No couriers available.")
        return
#Display courier list to the user so the user can choose one
    for c in couriers_list:
        print(f"{c['id']} - {c['name']} ({c['phone']})")

    courier_id = None
#This is user input validation, checking if courier with this ID exist
    while courier_id is None:
        try:
            selected = int(input("Select courier ID: "))
            if any(c["id"] == selected for c in couriers_list):
                courier_id = selected
            else:
                print("Invalid courier ID.")
        except ValueError:
            print("Enter a number.")

    flag = True
    basket = []
#Basket is used to store all products added to the order

    while flag:
        product, qty = _select_product_with_stock(conn)
        if product is None or qty is None:
            break
        # deduct from DB as soon as the item is added to the basket so stock stays accurate
        basket.append({
            "product_id": product['id'],
            "quantity": qty
        })

        while True:
            another = input("Add another product? y/n: ").lower()

            match another:
                case "y":
                    break
                case "n":
                    flag = False
                    break
                case _:
                    print("Invalid input. Choose Y for Yes, or N for No.")

    if not basket:
        print("No products added. Order cancelled.")
        return
#Preventing user from creating an empty order entry
    with conn.cursor() as cursor:

        try:
#Making sure the main order record is inserted as first
            cursor.execute("""
                INSERT INTO orders (
                    customer_name,
                    customer_address,
                    customer_phone,
                    courier_id,
                    status_id
                )
                VALUES (%s, %s, %s, %s, %s)
                RETURNING order_id
            """, (
                customer_name,
                customer_address,
                customer_phone,
                courier_id,
                1
            ))
#This is used to capture the newly created ID for this order
            order_id = cursor.fetchone()[0]
#Inserts each item in the basket into the order_items table in the database
            for item in basket:
                    cursor.execute("""
                        INSERT INTO order_items (
                            order_id,
                            product_id,
                            quantity
                        )
                        VALUES (%s, %s, %s)
                    """, (
                        order_id,
                        item["product_id"],
                        item["quantity"]
                    ))
#This reduces the stock quantity for each purchased product
            for item in basket:
                db.decrement_product_quantity(
                    conn,
                    item["product_id"],
                    item["quantity"]
                )

            conn.commit()
            print("Order successfully added.")
#Rollback option is used to prevent order being created partialy, if failed mid way
        except Exception as e:
            conn.rollback()
            print(f"Order failed and was rolled back: {e}")
            return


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
#Getting all orders available for editting
    orders = db.get_all_orders(conn)

    if not orders:
        print("No orders available.")
        return
    
#Shows orders to the user
    for order in orders:
        print(f"{order['id']} - {order['customer_name']}")

#Select order option from the displayed list
    try:
        order_id = int(input("Enter order ID to update: "))
    except ValueError:
        print("Invalid input.")
        return

    selected_order = None
    for o in orders:
        if o["id"] == order_id:
            selected_order = o
            break

    if not selected_order:
        print("Invalid order ID.")
        return
#This prints the order's elements, so the user can choose which part should be updated
    print("\nWhat would you like to update?")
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

    with conn.cursor() as cursor:

        try:
            match choice:
                case 1:
#Updating customer's name in the order
                    new_value = input("Enter new customer name: ").title()
                    cursor.execute("""
                        UPDATE orders
                        SET customer_name = %s
                        WHERE order_id = %s
                    """, (new_value, order_id))
                case 2:
#Updating customer's address in the order
                    new_value = input("Enter new customer address: ").title()
                    cursor.execute("""
                        UPDATE orders
                        SET customer_address = %s
                        WHERE order_id = %s
                    """, (new_value, order_id))
#Updates customer's phone number
                case 3:
                    new_value = input("Enter new customer phone: ")
                    cursor.execute("""
                        UPDATE orders
                        SET customer_phone = %s
                        WHERE order_id = %s
                    """, (new_value, order_id))
                case 4:
#Shows current products before choosing which to update
                    print("\nCurrent products:")
                    for p in selected_order["products"]:
                        print(p)

                    product_name = input("Enter product name to replace/add: ").title()
#Finds matching ptofuct ID using product's name
                    product_id = db.get_product_id_by_name(conn, product_name)
                    if not product_id:
                        print("Product not found.")
                        return

                    try:
                        quantity = int(input("Enter quantity: "))
                    except ValueError:
                        print("Invalid quantity.")
                        return

#Check if product already exists in order
                    cursor.execute("""
                        SELECT quantity
                        FROM order_items
                        WHERE order_id = %s AND product_id = %s
                    """, (order_id, product_id))

                    existing = cursor.fetchone()
#This let's the user update the quantity if 1 or more of this product
#Is already on that order
                    if existing:
                        cursor.execute("""
                            UPDATE order_items
                            SET quantity = %s
                            WHERE order_id = %s AND product_id = %s
                        """, (quantity, order_id, product_id))
                    else:
#This creates a brand new order item, if there was none of said product there
                        cursor.execute("""
                            INSERT INTO order_items (order_id, product_id, quantity)
                            VALUES (%s, %s, %s)
                        """, (order_id, product_id, quantity))
                case 5:
                    print("\nCurrent products:")
#Display all products in the selected order with numeric index
                    product_map = []

                    for index, p in enumerate(selected_order["products"], start=1):
                        print(f"{index}. {p}")
                        product_map.append(p)

                    user_input = input("Select product by number: ")
#Get user's input and handle exception, in case the input is not numeric
                    if not user_input.isdigit():
                        print("Invalid input.")
                        return

                    chosen = int(user_input)
#This validates that selection is within the available product range
                    if chosen < 1 or chosen > len(product_map):
                        print("Invalid selection.")
                        return

                    selected_product = product_map[chosen - 1]
                    product_name = selected_product.split(" x")[0]

                    product_id = db.get_product_id_by_name(conn, product_name)
#Safety check preventing app from breaking, in case product is not found
                    if not product_id:
                        print("Product not found.")
                        return

                    new_qty_input = input("Enter new quantity: ")

                    if not new_qty_input.isdigit():
                        print("Invalid input.")
                        return

                    new_qty = int(new_qty_input)
#This input ensures the input is greater than 0.
                    if new_qty <= 0:
                        print("Quantity must be greater than 0.")
                        return

                    cursor.execute("""
                        UPDATE order_items
                        SET quantity = %s
                        WHERE order_id = %s AND product_id = %s
                    """, (new_qty, order_id, product_id))

                    if cursor.rowcount == 0:
                        print("That product is not part of this order.")
                        conn.rollback()
                        return
#This persists the user's input into the data table
                    conn.commit()
                    print("Order updated successfully.")

        except ValueError:
            print("Invalid numeric input.")
        except Exception as e:
            conn.rollback()
            print(f"Update failed: {e}")
#This rollback is used to prevent partial updates of the database
