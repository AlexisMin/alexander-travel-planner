from models import Attraction
from destination import find_destination_by_id
from database import attraction_db

next_attraction_id = 1

# Task 1: Add an attraction
def add_attraction():
    pass

# Task 2: List all attractions
def list_attractions():
    pass

# Task 3: Search attractions by attraction name
def find_attractions(name):
    pass

# Task 4: Find attraction by ID
def find_attraction_by_id(attraction_id):
    pass

# Task 5: Update attraction by ID
def update_attraction():
    pass

# Task 6: Remove an attraction
def remove_attraction():
    pass

# Menu setting for attraction
def attraction_menu():
    flag = True
    while flag:
        print("--------------------------------------------")
        print("|          Attraction Management           |")
        print("--------------------------------------------")
        print("1. Create a new attraction")
        print("2. List all attractions")
        print("3. Search attractions by attraction name")
        print("4. Search an attraction by ID")
        print("5. Delete an attraction")
        print("6. Update an attraction")
        print("7. Go back to main menu")
        print()

        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                pass
            elif choice == 2:
                list_attractions()
            elif choice == 3:
                name = input("Enter a name to search any attraction: ")
                find_attractions(name)
            elif choice == 4:
                attraction_id = int(input("Enter a specific id to search for an attraction: "))
                found = find_attraction_by_id(attraction_id)
                if found is not None:
                    found.print_travel_itinerary()
                else:
                    print("Itinerary not found!")
            elif choice == 5:
                attraction_id = int(input("Enter an attraction ID to remove from list: "))
                remove_attraction(attraction_id)
            elif choice == 6:
                update_attraction()
            elif choice == 7:
                flag = False
            else: 
                print("Invalid choice!")
        except ValueError:
            print("Invalid input! Please enter a valid number.")