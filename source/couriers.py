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
    #if not couriers:
    #    print("There are no couriers yet")
    #    return
    #for courier in couriers:
    #    print(f"ID: {courier["id"]} - {courier["name"]} {courier["phone"]}")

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

def add_couriers(couriers):

    name = input("Enter new courier name: ").title()
    phone = input("Enter courier phone number: ")
    
    for c in couriers:
        if c["name"] == name and c["phone"] == phone:
            print("A courier with these details already exists")
            return
        
    courier = {
        "id" : next_id(couriers),
        "name" : name,
        "phone": phone
    }
    
    couriers.append(courier)
    print(f"{name} has been added to the list with {courier['id']}.")

def find_courier_by_id(couriers, courier_id):
    for c in couriers:
        if c["id"] == courier_id:
            return c
    return None

def update_couriers(couriers):
    
    view_couriers(couriers)
    
    user_input = input("Enter the ID of a courier you want to update: ")
    if not user_input.isdigit():
        print("Please enter a number")
        return
    courier_id = int(user_input)
    
    courier = find_courier_by_id(couriers, courier_id)
    if courier is None:
        print(f"No courier found with id{courier_id}")
        return
    
    new_name = input(f"New name (current: {courier['name']}, blank to keep): ").title()
    if new_name:
        courier["name"] = new_name
    
    new_phone = input(f"New phone (current: {courier['phone']}, blank to keep): ")
    if new_phone:
        courier["phone"] = new_phone
    
    print(f"Courier {courier_id} updated: {courier['name']} ({courier['phone']}).")
    

def delete_courier(couriers):
    
    view_couriers(couriers)
    
    user_input = input("Enter the ID of the courier to delete: ")
    if not user_input.isdigit():
        print("Please enter a number.")
        return
    courier_id = int(user_input)
    
    courier = find_courier_by_id(couriers, courier_id)
    if courier is None:
        print(f"No courier found with ID {courier_id}.")
        return
    
    name = courier["name"]
    couriers.remove(courier)
    print(f"{name} (ID {courier_id}) deleted.")
    

