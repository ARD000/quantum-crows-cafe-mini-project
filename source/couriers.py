def couriers_menu(couriers):

    menu_choice = -1

    while menu_choice != 0:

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


# Load data once
couriers = load_couriers("couriers.txt")


# Debug print (optional)
while True:
    print(couriers)
    break


# Main program loop
while True:
    print("\nCourier Menu")
    print("0. Exit")
    print("1. View couriers")
    print("2. Add courier")
    print("3. Update courier")
    print("4. Delete courier")

    option = input("Choose option: ")

    if option == "0":
        save_couriers("couriers.txt", couriers)
        print("Saved. Goodbye!")
        break

    elif option == "1":
        print("\nCouriers:")
        for i, courier in enumerate(couriers):
            print(f"{i}: {courier}")

    elif option == "2":
        name = input("Enter courier name: ")
        couriers.append(name)
        save_couriers("couriers.txt", couriers)
        print("Courier added.")

    elif option == "3":
        for i, courier in enumerate(couriers):
            print(f"{i}: {courier}")

        index = input("Enter index to update: ")

        if index.isdigit():
            index = int(index)
            if 0 <= index < len(couriers):
                new_name = input("Enter new name: ")
                if new_name.strip() != "":
                    couriers[index] = new_name
                    save_couriers("couriers.txt", couriers)
                    print("Courier updated.")
                else:
                    print("No changes made.")
            else:
                print("Invalid index.")
        else:
            print("Please enter a number.")

    elif option == "4":
        for i, courier in enumerate(couriers):
            print(f"{i}: {courier}")

        index = input("Enter index to delete: ")

        if index.isdigit():
            index = int(index)
            if 0 <= index < len(couriers):
                deleted = couriers.pop(index)
                save_couriers("couriers.txt", couriers)
                print(f"{deleted} deleted.")
            else:
                print("Invalid index.")
        else:
            print("Please enter a number.")

    else:
        print("Invalid option.")

    def view_couriers(courier_list):
        for courier in courier_list:
            print(courier)