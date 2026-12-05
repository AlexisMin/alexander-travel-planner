from destination import destination_menu
from itinerary import itinerary_menu
from budget import budget_calculator
from attraction import attraction_menu
from planner import plan_trip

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
            elif choice == 2:
                itinerary_menu()
            elif choice == 3:
                itinerary_id = int(input("Enter travel itinerary ID: "))
                budget_calculator(itinerary_id)
            elif choice == 4:
                attraction_menu()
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
    main_menu()

if __name__ == "__main__":
    main()