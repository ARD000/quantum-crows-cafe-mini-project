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


couriers = load_couriers("couriers.txt")


while True:
    print(couriers)
    break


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