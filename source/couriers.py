import db

def couriers_menu(conn):
    menu_choice = -1

    while menu_choice !=0:

        print("0 - Return to Main Menu")
        print("1 - View Couriers")
        print("2 - Add New Courier")
        print("3 - Update Courier")
        print("4 - Delete Courier")

        menu_choice = int(input("Enter choice: "))

        match menu_choice:
            case 0:
                print("Returning to the main menu...")
            case 1:
                view_couriers(conn)
            case 2:
                add_couriers(conn)
            case 3:
                update_couriers(conn)
            case 4:
                try:
                    delete_courier(conn)
                except Exception as e:
                    print(f"The exception is {e}")
            case _:
                print("Invalid menu choice.")
                
def view_couriers(conn):
    couriers = db.get_all_couriers(conn)
    if not couriers:
        print("No couriers available!")
        return

    for courier in couriers:
        print(f"ID: {courier['id']} Name: {courier['name']} Phone {courier['phone']}")

def next_id(items):
    if not items:
        return 1

    ids = []
    for item in items:
        ids.append(item["id"])
    return max(ids) + 1

def add_couriers(conn):

    courier_name = input("Enter courier name: ")
    courier_phone = input("Enter courier phone: ")
    
    existing = db.get_all_couriers(conn)

    for c in existing:
        if c["name"] == courier_name:
            print("This courier already exists!")
            return

    db.insert_courier(conn, courier_name, courier_phone)
    print(f"{courier_name} has been added to the list.")

    def find_courier_by_id(couriers, courier_id):
        for c in couriers:
            if c["id"] == courier_id:
                return c
        return None

def update_couriers(conn):
    
    courier = select_courier(conn)
    if not courier:
        return

    courier_id = str(courier['id'])
    new_name = get_new_courier_name(conn, courier['name'], courier_id)
    new_phone = get_new_courier_phone(conn, courier['phone'], courier_id)
    
    db.update_courier_in_db(conn, courier_id, new_name, new_phone)
    
def select_courier(conn):
    
    view_couriers(conn)

    courier_id = input("Enter courier ID: ").strip()
    couriers = db.get_all_couriers(conn)
    for p in couriers:
        if str(p['id']) == courier_id:
            return p
    print("Courier not found.")
    return None    
    
def update_product(conn):
    courier = select_courier(conn)
    if not courier:
        return

    courier_id = str(courier['id'])
    new_name = get_new_courier_name(conn, courier['name'], courier_id)
    new_phone = get_new_courier_phone(conn, courier['phone'], courier_id)
    
    db.update_courier_in_db(conn, courier_id, new_name, new_phone)


def delete_courier(conn):
    
    courier = select_courier(conn)
    if not courier:
        return

    print(courier)

    while True:
        confirm = input(f"Are you sure you want to delete {courier['name']}? y/n ").lower()
        match confirm:
            case "y":
                db.delete_courier_in_db(conn, courier['id'])
                break
            case "n":
                print("Delete cancelled.")
                break
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")

def get_new_courier_name(conn, current_name, courier_id):
    while True:
        name_choice = input("Do you want to change the name? y/n ").lower()
        match name_choice:
            case "y":
                new_name = input("Enter new courier name: ").strip().lower()
                if not new_name:
                    print("Name cannot be empty.")
                else:
                    couriers = db.get_all_couriers(conn)
                    name_taken = False
                    for p in couriers:
                        if p['name'] == new_name and str(p['id']) != courier_id:
                            name_taken = True
                            break
                    if name_taken:
                        print("A courier with this name already exists.")
                    else:
                        return new_name
            case "n":
                return current_name
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")

def get_new_courier_phone(conn, current_phone, courier_id):
    while True:
        phone_choice = input("Do you want to change the phone number? y/n ").lower()
        match phone_choice:
            case "y":
                new_phone = input("Enter new courier phone: ").strip().lower()
                if not new_phone:
                    print("Phone cannot be empty.")
                else:
                    couriers = db.get_all_couriers(conn)
                    phone_taken = False
                    for p in couriers:
                        if p['phone'] == new_phone and str(p['id']) != courier_id:
                            phone_taken = True
                            break
                    if phone_taken:
                        print("A courier with this name already exists.")
                    else:
                        return new_phone
            case "n":
                return current_phone
            case _:
                print("Invalid input. Press Y for Yes, or N for No.")