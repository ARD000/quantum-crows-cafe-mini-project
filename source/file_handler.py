# order.csv & product.csv >>> file_handler >>> app.py>>>order.Py

# order.csv & product.csv <<< file_handler <<< app.py <<< order.Py

#Load products.csv file
import csv

def open_product_file(filename):
    products = [] 

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    products.append({
                        'id': int(row['id']),
                        'name': row['name'].strip().lower(),
                        'price': float(row['price'])
                    })
                except (ValueError, KeyError):
                    continue

    except FileNotFoundError:
        print("File not found.")
    return products

#Save onto products.csv file
def save_product_file(filename, product_list): 
    try:
        with open(filename, "w", newline="") as file:
            fieldnames = ['id', 'name', 'price']
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(product_list)

    except Exception as e:
            print(f"Error saving file: {e}")

  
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
