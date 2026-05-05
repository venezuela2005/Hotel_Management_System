from guest import add_guest
from rooms import view_available_rooms
from booking import book_room, checkout

def main():
    while True:
        print("\n===== HOTEL MANAGEMENT SYSTEM =====")
        print("1. Add Guest")
        print("2. View Available Rooms")
        print("3. Book Room")
        print("4. Checkout")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_guest()
        elif choice == '2':
            view_available_rooms()
        elif choice == '3':
            book_room()
        elif choice == '4':
            checkout()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()