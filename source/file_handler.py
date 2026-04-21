# order.txt & product.txt >>> file_handler >>> app.py>>>order.Py

# order.txt & product.txt <<< file_handler <<< app.py <<< order.Py

#Load products file
def open_product_file(filename):
    my_list = []
    try:
        with open(filename, "r") as file:
            my_list= [line.strip() for line in file]
        print(my_list)
    except FileNotFoundError as fnfe:
        print(f"file not found {fnfe}")
    return my_list
  
#Load orders file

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

#Save onto orders file

#Load couriers file

def open_courier_file(filename):
    courier_list = []
    try:
        with open(filename, "r") as file:
            couriers = [line.strip() for line in file]
        return couriers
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