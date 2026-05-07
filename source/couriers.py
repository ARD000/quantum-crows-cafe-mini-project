def couriers_menu(couriers):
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
                view_couriers(couriers)
            case 2:
                add_couriers(couriers)
            case 3:
                update_couriers(couriers)
            case 4:
                try:
                    delete_courier(couriers)
                except Exception as e:
                    print(f"The exception is {e}")
            case _:
                print("Invalid menu choice.")
                
def view_couriers(couriers):
    for x, item in enumerate(couriers, start=1):
        print(f"{x}. {item}")

def add_couriers(couriers):
    courier_name = input("Enter new courier name: ")
    if courier_name not in couriers:
        couriers.append(courier_name)
        print(f"{courier_name} has been added to the list.")
    else:
        print("This courier already exists.")

def update_couriers(couriers):
    courier_name = input("Enter the name of a courier you want to update: ").lower()
    if courier_name in couriers:
        updated_name = input("Enter new courier name: ").lower()
        if updated_name in couriers: 
            print("Courier name already exists.")
        else:
            index = couriers.index(courier_name)
            couriers[index] = updated_name
            print(f"{courier_name} updated to {updated_name}.")
    else:
        print(f"{courier_name} not found.")

def delete_courier(couriers):
    view_couriers(couriers)
    courier_to_delete = int(input('Enter the courier to delete: '))
    index = courier_to_delete -1
    couriers.pop(index)
    print(f'Courier {courier_to_delete} deleted')
