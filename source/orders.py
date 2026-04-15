def order_menu(orders, products):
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
                print("Print Orders")
            case 2:
                print("Create New Order")
            case 3:
                print("Update Existing Order Status")
            case 4:
                print("Update Existing Order")
            case 5:
                 print("delete order")
                 delete_order(orders)
            case _:
                print("Invalid choice")


def select_product(products):
    for index, product in enumerate(products):
        print(f"{index + 1} - {product}")
    chosen_product = int(input("Select Product by Number From The List: "))
    return products[chosen_product - 1]
    

def add_order(orders, products):
    
    customer_name = input("Enter customer name here: ").title()
    customer_address = input("Enter customer address here: ").title()
    customer_phone = input("Enter customer phone number here: ")

    order = {
        "customer_name": customer_name,
        "customer_address": customer_address,
        "customer_phone": customer_phone,
        "status": "preparing"
    }
    orders.append(order)
    print("Order sucessfully added.")
                                            ##These two functions above /\ need a 'match' command implemented later on!

def view_order(orders):
    if not orders:
        print("There is nothing here yet.")
    else:
        for order in orders:
            print(f"Customer name: {order['customer_name']}")
            print(f"Customer address: {order['customer_address']}")
            print(f"Customer phone is: {order['customer_phone']}")
            print(f"Status of this order is: {order['status']}")
            print("-" * 20)
            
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

#Text file for storing orders, products, and progress. 
#Functions add order to list
#Function to update order status
#Create, delete, view order functions
#View current/past orders
#Update order/cancel order
