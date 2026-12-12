from models import TravelItinerary
from destination import find_destination_by_id
from database import travel_itinerary_db

next_itinerary_id = 1


# Task 1: Add an itinerary
def add_itinerary(traveller_name, destination_id, trip_duration, preferences=None):
    global next_itinerary_id

    if (find_destination_by_id(destination_id) and trip_duration >= 1):
        new_travel_itinerary = TravelItinerary(next_itinerary_id, traveller_name, destination_id, trip_duration, preferences)
        travel_itinerary_db.append(new_travel_itinerary)
        print(f"{traveller_name} was added successfully for destination {destination_id}!\n Itinerary ID: {next_itinerary_id}")
        next_itinerary_id += 1
        print()
    else:
        print(f"Destination {destination_id} is not found or total days is less than 1!")
        print()
        return


# Task 2: List all itineraries
def list_itineraries():
    if not travel_itinerary_db:
        print("There are no travel itineraries in the database!")
        print()
    else:
        for i in range(len(travel_itinerary_db)):
            t = travel_itinerary_db[i]
            t.print_travel_itinerary()
            print()


# Task 3: Search itineraries by traveller's name
def find_itineraries(name):
    related_itineraries = []

    for i in range(len(travel_itinerary_db)):
        if name.lower() in travel_itinerary_db[i].traveller_name.lower():
            related_i = travel_itinerary_db[i]
            related_itineraries.append(related_i)

    if not related_itineraries:
        print(f"There is no match found for {name}!")
    else:
        for i in range(len(related_itineraries)):
            related_i = related_itineraries[i]
            related_i.print_travel_itinerary()
            print()


# Task 4: Find itinerary by ID
def find_itinerary_by_id(search_id):
    for i in range(len(travel_itinerary_db)):
        if search_id == travel_itinerary_db[i].itinerary_id:
            found_i = travel_itinerary_db[i]
            return found_i

    return None



# Task 5: Update itinerary by ID
def update_itinerary():
    try:
        itinerary_id = int(input("Enter itinerary ID to search itinerary: "))
        itinerary = find_itinerary_by_id(itinerary_id)
        if not itinerary:
            print("Itinerary not found to update!")
            return None
        else:
            itinerary.print_travel_itinerary()
            confirm = input("Do you want to change data? (Yes/No): ")
            if confirm.lower() == "yes":
                new_name = input("Enter a new name: ")
                new_destination_id = int(input("Enter a new destination ID: "))
                new_days = int(input("Enter a new total number of days: "))
                if not find_destination_by_id(new_destination_id):
                    print("Destination not found!")
                    return
                if new_days < 1:
                    print("Trip duration must be at least 1 day!")
                    return
                new_preferences = select_preferences()
                itinerary.traveller_name = new_name
                itinerary.destination_id = new_destination_id
                itinerary.trip_duration = new_days
                itinerary.preferences = new_preferences
                print("Travel itinerary updated successfully!")
                itinerary.print_travel_itinerary()
            elif confirm.lower() == "no":
                print("Change is not made")
                return
            else:
                print("Invalid confirmation!")
    except ValueError:
        print("Invalid input! Please enter a valid number.")


# Task 6: Remove an itinerary
def remove_itinerary(itinerary_id):
    for i in range(len(travel_itinerary_db)):
        if itinerary_id == travel_itinerary_db[i].itinerary_id:
            confirm = input("Are you sure you want to delete? (Yes/No): ")
            if confirm.lower() == "yes":
                travel_itinerary_db.pop(i)
                print(f"Itinerary {itinerary_id} is deleted!")
                print()
                return            
            elif confirm.lower() == "no":
                print(f"Itinerary {itinerary_id} was not deleted!")
                print()
                return
            else:
                print("Invalid confirmation!")
                print()
                return
            
    print(f"Itinerary {itinerary_id} not found!")
    print()

def restore_itinerary_id():
    global next_itinerary_id
    highest_id = 0
    for i in range(len(travel_itinerary_db)):
        if travel_itinerary_db[i].itinerary_id > highest_id:
            highest_id = travel_itinerary_db[i].itinerary_id
    next_itinerary_id = highest_id + 1

def select_preferences():
    categories =["Historical", "Religious", "Shopping", "Nature", "Relaxation", "Sightseeing"]
    print("Available Travel Preferences: ")
    print("1. Historical")
    print("2. Religious")
    print("3. Shopping")
    print("4. Nature")
    print("5. Relaxation")
    print("6. Sightseeing")
    print()
    choices = input("Enter your preferences (e.g., 1, 3, 5): ")

    if not choices.strip():
        return []

    result = choices.split(",")
    selected_preferences = []
    for i in range(len(result)):
        try:
            number = int(result[i])
            if number >= 1 and number <= len(categories):
                if categories[number - 1] not in selected_preferences:
                    selected_preferences.append(categories[number - 1])
            else:
                print("Invalid preference!")
        except ValueError:
            print("Wrong data type!")

    return selected_preferences



# Menu setting for itinerary
def itinerary_menu():
    flag = True
    while flag:
        print("--------------------------------------------")
        print("|       Travel Itinerary Management        |")
        print("--------------------------------------------")
        print("1. Create a new travel itinerary")
        print("2. List all travel itineraries")
        print("3. Search itineraries by traveller name")
        print("4. Search an itinerary by ID")
        print("5. Delete an itinerary")
        print("6. Update an itinerary")
        print("7. Go back to main menu")
        print()

        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                name = input("Enter a traveler's name: ")
                destination_id = int(input("Enter a destination ID: "))
                trip_duration = int(input("Enter a total number of days: "))
                preferences = select_preferences()
                add_itinerary(name, destination_id, trip_duration, preferences)
            elif choice == 2:
                list_itineraries()
            elif choice == 3:
                name = input("Enter a traveller name to search any itinerary: ")
                find_itineraries(name)
            elif choice == 4:
                itinerary_id = int(input("Enter a specific id to search for an itinerary: "))
                found = find_itinerary_by_id(itinerary_id)
                if found is not None:
                    found.print_travel_itinerary()
                else:
                    print("Itinerary not found!")
            elif choice == 5:
                itinerary_id = int(input("Enter an itinerary ID to remove from list: "))
                remove_itinerary(itinerary_id)
            elif choice == 6:
                update_itinerary()
            elif choice == 7:
                flag = False
            else: 
                print("Invalid choice!")
        except ValueError:
            print("Invalid input! Please enter a valid number.")