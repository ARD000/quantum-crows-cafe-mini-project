import csv

#Load products file
def open_product_file(filename):
    my_list = []
    try:
        with open(filename, "r") as file:
            my_list = [line.strip() for line in file]
    except FileNotFoundError as fnfe:
        print(f"file not found {fnfe}")
    return my_list

#Save onto products file
def save_product_file(filename, product_list): 
    try:
        with open(filename, "w") as file:
            for item in product_list:
                file.write(item + "\n")
    except FileNotFoundError as fnfe:
        print(f"file not found {fnfe}")
  
#Load orders file
def open_order_file(filename):
    order_list = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split("|")
                
                order = {
                    "customer_name": parts[0],
                    "customer_address": parts[1],
                    "customer_phone": parts[2],
                    "products": parts[3].split(",") if parts[3] else [],
                    "courier": parts[4],
                    "status": parts[5],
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
                    f"{order['customer_address']}|"
                    f"{order['customer_phone']}|"
                    f"{','.join(order['products'])}|"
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
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # IDs are stored as strings in CSV — convert back to int
                row["id"] = int(row["id"])
                courier_list.append(row)
    except FileNotFoundError:
        print(f"Courier file not found, starting with empty list.")
    return courier_list
    
#Save couriers file
def save_couriers_file(filename, couriers):
    try:
        with open(filename, "w", newline="") as file:
            fieldnames = ["id", "name", "phone"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(couriers)
    except OSError as e:
        print(f"Couldn't save couriers: {e}")
