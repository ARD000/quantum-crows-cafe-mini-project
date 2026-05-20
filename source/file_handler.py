import csv

# def open_product_file(filename):
#     products = []

#     try:
#         with open(filename, "r", newline="") as file:
#             reader = csv.DictReader(file)

#             for row in reader:
#                 try:
#                     products.append({
#                         'id': int(row['id']),
#                         'name': row['name'].strip().lower(),
#                         'price': float(row['price'])
#                     })
#                 except (ValueError, KeyError):
#                     continue

#     except FileNotFoundError:
#         print("File not found.")
#     return products

# #Save onto products.csv file
def save_product_file(filename, product_list): 
        try:
            with open(filename, "w", newline="") as file:
                fieldnames = ['id', 'name', 'price', 'quantity']
                writer = csv.DictWriter(file, fieldnames=fieldnames)

                writer.writeheader()
                writer.writerows(product_list)

        except Exception as e:
                print(f"Error saving file: {e}")


#Load orders file
#def open_order_file(filename):
#    order_list = []
#    try:
#        with open(filename, "r", newline='') as file:
#            reader=csv.DictReader(file)
#            for row in reader:
#                order_list.append(row)
#            
#    except FileNotFoundError as fnfe:
#        print(f"File not found {fnfe}")

#    return order_list

#Save order file
def save_order_file(filename, order_list):
        try:
            with open(filename, "w", newline='') as file:
                fieldnames = [
                        "id",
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
# def open_courier_file(filename):
#     courier_list = []
#     try:
#         with open(filename, "r", newline="") as file:
#             reader = csv.DictReader(file)
#             for row in reader:
#                 # IDs are stored as strings in CSV — convert back to int
#                 row["id"] = int(row["id"])
#                 courier_list.append(row)
#     except FileNotFoundError:
#         print(f"Courier file not found, starting with empty list.")
#     return courier_list
    
# #Save couriers file
def save_couriers_file(filename, couriers):
        try:
            with open(filename, "w", newline="") as file:
                fieldnames = ["id", "name", "phone"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(couriers)
        except OSError as e:
            print(f"Couldn't save couriers: {e}")
