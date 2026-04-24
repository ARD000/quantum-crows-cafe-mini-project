def load_couriers(filename): 
    try: 
        with open(filename, "r") as file: 
            return [line.strip() for line in file.readlines()] 
    except FileNotFoundError: 
        return [] 

def save_couriers(filename, couriers): 
    with open(filename, "w") as file: 
        for courier in couriers: 
            file.write(courier + "\n")


# NOW call it
couriers = load_couriers("couriers.txt")

 
 




 