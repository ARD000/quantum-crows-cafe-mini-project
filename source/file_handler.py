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

#Save onto orders file