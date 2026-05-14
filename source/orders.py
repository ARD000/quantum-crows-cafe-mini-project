import db

#order_menu now takes conn as its first argument so we can hit the DB for stock checks
def order_menu(conn, orders, couriers):
    """Order Menu"""
    menu_choice = -1
    while menu_choice != 0:

        print("0 - Return to Main Menu")
        print("1 - Print Order List")
        print("2 - Create New Order")
        print("3 - Update Existing Order Status")
        print("4 - Update Existing Order")
        print("5 - Delete Order")

        menu_choice = int(input("Enter your choice: "))

        match menu_choice:
            case 0:
                print("Return to Main Menu")
            case 1:
                print("View Orders")
                view_orders(orders)
            case 2:
                print("Create New Order")
                add_order(conn, orders, couriers)
            case 3:
                print("Update Existing Order Status")
                update_existing_order_status(orders)
            case 4:
                print("Update Existing Order")
                update_existing_order(orders)
            case 5:
                print("delete order")
                delete_order(orders)
            case _:
                print("Invalid choice")

order_status = ["Sent to Restaurant", "Preparing", "Out for Delivery", "Completed"]

# helper that does a live DB stock check before showing products to the user
# only products with quantity > 0 are shown - never see out of stock items
# also validates the requested quantity against what's actually available before returning
def _select_product_with_stock(conn):
    all_products = db.get_all_products(conn)
    available = [p for p in all_products if p['quantity'] > 0]

    if not available:
        print("No products are currently in stock.")
        return None, 0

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


def select_courier(couriers):  #Added select courier function to select courier name with its index
    for index, courier in enumerate(couriers):
        print(f"{index + 1} - {courier}")
    chosen_courier = int(input("Select Courier by Number From The List: "))
    if 1 <= chosen_courier <= len(couriers):
        return couriers[chosen_courier -1]
    print(f"Please enter a number between 1 and {len(couriers)}.")

def add_order(conn, orders, couriers):

    customer_name = input("Enter customer name here: ").title()
    customer_address = input("Enter customer address here: ").title()
    customer_phone = input("Enter customer phone number here: ")

    flag = True
    basket = []
    while flag:
        product, qty = _select_product_with_stock(conn)
        if product is None:
            break
        # deduct from DB as soon as the item is added to the basket so stock stays accurate
        db.decrement_product_quantity(conn, product['id'], qty)
        basket.append(product['name'])
        another = input("Add another product? y/n: ")
        if another == "y":
            pass
        elif another == "n":
            flag = False
        else:
            print("Invalid Input, try again")

    # guard against saving an empty order if nothing was added or nothing was in stock
    if not basket:
        print("No products added. Order cancelled.")
        return

    order = {
        "customer_name": customer_name,
        "customer_address": customer_address,
        "customer_phone": customer_phone,
        "products": basket,
        "courier": select_courier(couriers),
        "status" : order_status[0]
    }
    orders.append(order)
    print("Order sucessfully added.")
                                            ##These two functions above /\ need a 'match' command implemented later on!

def view_orders(orders):
    x = 0

    if not orders:
        print("There is nothing here yet.")
    else:
        for order in orders:
            print(f"Order {x}")
            print(f"Products: {order['products']}")
            print(f"Customer name: {order['customer_name']}")
            print(f"Customer address: {order['customer_address']}")
            print(f"Customer phone is: {order['customer_phone']}")
            print(f"Status of this order is: {order['status']}")
            print(f"Your courier is: {order['courier']}")
            print("-" * 20)
            x += 1

def delete_order(orders): #added deleted orders
    if not orders:
        print("No orders to delete.")
        return

    for index, order in enumerate(orders):
        print(f"{index} - {order['customer_name']} ({order['status']})")

    choice = int(input("Enter the order number to delete: "))

    if 0 <= choice < len(orders):
        removed_order = orders.pop(choice)
        print(f"Order for {removed_order['customer_name']} deleted.")
    else:
        print("Invalid selection.")

def update_existing_order_status(orders):
    for index, order in enumerate(orders):
        print(f"{index} - {order['customer_name']} ({order['status']})") #Shows order with index so can pick and update
    order_number = int(input("Enter the order number to update: "))
    if 0 <= order_number < len(orders):
        order = orders[order_number]
        print(f"Current status of order for {order['customer_name']} is: {order['status']}")
        #This should show the status list in enumarate and let user pick status options not freely type anything to status
        #for example you can set status to 0 or anything you want like "james"
        #could do a select_order status function like select product, and couriers same logic
        status = input("Enter status: ")
        orders[order_number]["status"] = status
        print(f"Order Status Updated to {status}")
    else:
        print("Invalid Order Number.")

def update_existing_order(orders):
    order_number = int(input("Enter the order number to update: "))
    if 0 <= order_number < len(orders):
        order = orders[order_number]

        print("Available fields to update:")
        for key in order:
            print(f"- {key}")

        field_name = input("Enter the field name to update: ")

        if field_name in order:
            if field_name == "products":
                print("Updating products list")
                new_products = input("Enter products (comma separated): ").split(",")
                order[field_name] = new_products
            else:
                new_value = input(f"Enter new value for {field_name}: ")
                order[field_name] = new_value
            print("Order updated.")
        else:
            print("Invalid field name.")
    else:
        print("Invalid order number.")


#Text file for storing orders, products, and progress.
#Functions add order to list
#Function to update order status
#Create, delete, view order functions
#View current/past orders
#Update order/cancel order