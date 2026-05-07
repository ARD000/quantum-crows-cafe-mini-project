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
        with open(filename, "r", newline='') as file:
            reader=csv.DictReader(file)
            for row in reader:
                order_list.append(row)
            
    except FileNotFoundError as fnfe:
        print(f"File not found {fnfe}")

    print(order_list)
    return order_list

#Save order file
def save_order_file(filename, order_list):
    try:
        with open(filename, "w", newline='') as file:
            fieldnames = [
                    "customer_name",
                    "customer_address",
                    "customer_phone",
                    "products",
                    "courier",
                    "status"
            ]

            writer=csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(order_list)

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
