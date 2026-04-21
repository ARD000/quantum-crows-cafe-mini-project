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
                view_courier(couriers)
            case 2:
                add_couriers(couriers)
            case 3:
                update_couriers(couriers)
            case 4:
                delete_couriers(couriers)
            case _:
                print("Invalid menu choice.")