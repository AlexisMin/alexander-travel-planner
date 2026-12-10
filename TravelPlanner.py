from destination import destination_menu, restore_destination_id
from itinerary import itinerary_menu, restore_itinerary_id
from budget import budget_calculator
from attraction import attraction_menu, restore_attraction_id
from planner import plan_trip
from persistence import load_data, save_data

# Main Menu
def main_menu():
    flag = True
    while flag:
        print("--------------------------------------------")
        print("|         Alexander Travel & Tour          |")
        print("--------------------------------------------")
        print("1. Destination Management")
        print("2. Travel Itinerary Management")
        print("3. Travel Budget Calculator")
        print("4. Attraction Management")
        print("5. Automated Itinerary Generator")
        print("6. Exit Application")
        print()

        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                destination_menu()
                save_data()
            elif choice == 2:
                itinerary_menu()
                save_data()
            elif choice == 3:
                itinerary_id = int(input("Enter travel itinerary ID: "))
                budget_calculator(itinerary_id)
            elif choice == 4:
                attraction_menu()
                save_data()
            elif choice == 5:
                itinerary_id = int(input("Enter itinerary ID: "))
                plan_trip(itinerary_id)
            elif choice == 6:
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
    # Load saved data
    load_data()

    # Restore all three ID counters
    restore_destination_id()
    restore_itinerary_id()
    restore_attraction_id()

    # Display main menu
    main_menu()

if __name__ == "__main__":
    main()