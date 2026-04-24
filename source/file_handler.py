# order.txt & product.txt >>> file_handler >>> app.py>>>order.Py

# order.txt & product.txt <<< file_handler <<< app.py <<< order.Py

#Load products file
def open_product_file(filename):
    my_list = []
    try:
        with open(filename, "r") as file:
            my_list = [line.strip() for line in file]
        print(my_list)
    except FileNotFoundError as fnfe:
        print(f"file not found {fnfe}")
    return my_list

#Save onto products file
def save_product_file(filename, product_list):
    my_list = []  
    try:
        with open(filename, "w") as file:
            for item in product_list:
                file.write(item + "\n")
    except FileNotFoundError as fnfe:
        print(f"file not found {fnfe}")
    return my_list
  
#Load orders file
def open_order_file(filename):
    order_list = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split("|")
                
                order = {
                    "customer_name": parts[0],
                    "items": parts[1].split(",") if parts[1] else [],
                    "courier": parts[2],
                    "status": parts[3],
                }
                
                order_list.append(order)
    except FileNotFoundError as fnfe:
        print(f"File not found {fnfe}")
    return order_list

#Save order file
def save_order_file(filename, order_list):
    try:
        with open(filename, "w") as file:
            for order in order_list:
                line = (
                    f"{order['customer_name']}|"
                    f"{','.join(order['items'])}|"
                    f"{order['courier']}|"
                    f"{order['status']}"
                )
                file.write(line + "\n")
    except FileNotFoundError as fnfe:
        print(f"File not found {fnfe}")
        
                
#Load couriers file
def open_courier_file(filename):
    courier_list = []
    try:
        with open(filename, "r") as file:
            courier_list = [line.strip() for line in file]
        return courier_list
    except FileNotFoundError as fnfe:
        print(f"File not found {fnfe}")
        return courier_list
    
#Save couriers file
def save_couriers_file(filename, couriers):
    try:
        with open(filename, "w") as file:
            for courier in couriers:
                file.write(courier + "\n")
    except FileNotFoundError as fnfe:
        print(f"File not found {fnfe}")

#changes