from destination import destination_menu
from itinerary import itinerary_menu

# Main Menu
def main_menu():
    flag = True
    while flag:
        print("--------------------------------------------")
        print("|         Alexander Travel & Tour          |")
        print("--------------------------------------------")
        print("1. Destination Management")
        print("2. Travel Itinerary Management")
        print("3. Exit Application")
        print()

        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                destination_menu()
            elif choice == 2:
                itinerary_menu()
            elif choice == 3:
                print("Thanks for using the service from Alexander Travel & Tour!")
                print("See you soon! :-)")
                flag = False
            else:
                print("Invalid choice!")
        except ValueError:
            print("Invalid input! Please enter a valid number.")

# ==========================================
# Manual Testing
# ==========================================
def main():
    main_menu()

if __name__ == "__main__":
    main()