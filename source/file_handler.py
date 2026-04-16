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