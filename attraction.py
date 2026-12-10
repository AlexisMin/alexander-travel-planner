from models import Attraction
from destination import find_destination_by_id
from database import attraction_db

next_attraction_id = 1

# Task 1: Add an attraction
def add_attraction(destination_id, attraction_name, city, category, visit_duration):
    global next_attraction_id

    if(find_destination_by_id(destination_id) and visit_duration >= 1):
        new_attraction = Attraction(next_attraction_id, destination_id, attraction_name, city, category, visit_duration)
        attraction_db.append(new_attraction)
        print(f"{attraction_name} was added successfully for destination {destination_id}!\n Attraction ID: {next_attraction_id}")
        next_attraction_id += 1
        print()
    else:
        print(f"Destination {destination_id} is not found or visit duration is less than 1 hour!")
        print()
        return


# Task 2: List all attractions
def list_attractions():
    if not attraction_db:
        print("There are no attractions in the database!")
        print()
    else:
        for i in range(len(attraction_db)):
            a = attraction_db[i]
            a.print_attraction()
            print()

# Task 3: Search attractions by attraction name
def find_attractions(name):
    related_attractions = []

    for i in range(len(attraction_db)):
        if name.lower() in attraction_db[i].attraction_name.lower():
            related_a = attraction_db[i]
            related_attractions.append(related_a)

    if not related_attractions:
        print(f"There is no match found for {name}!")
    else:
        for i in range(len(related_attractions)):
            related_a = related_attractions[i]
            related_a.print_attraction()
            print()

# Task 4: Find attraction by ID
def find_attraction_by_id(search_id):
    for i in range(len(attraction_db)):
        if search_id == attraction_db[i].attraction_id:
            found_a = attraction_db[i]
            return found_a

    return None

# Task 5: Update attraction by ID
def update_attraction():
    try:
        attraction_id = int(input("Enter attraction ID to search attraction: "))
        attraction = find_attraction_by_id(attraction_id)
        if not attraction:
            print("Attraction not found to update!")
            return None
        else:
            attraction.print_attraction()
            confirm = input("Do you want to change data? (Yes/No): ")
            if confirm.lower() == "yes":
                new_destination_id = int(input("Enter a new destination ID: "))
                new_attraction = input("Enter a new attraction: ")
                new_city = input("Enter a new city: ")
                new_category = input("Enter a new category: ")
                new_hours = int(input("Enter a new total hours of visit: "))
                if not find_destination_by_id(new_destination_id):
                    print("Destination not found!")
                    return
                if new_hours < 1:
                    print("Visit duration must be at least 1 hour!")
                    return
                attraction.destination_id = new_destination_id
                attraction.attraction_name = new_attraction
                attraction.city = new_city
                attraction.category = new_category
                attraction.visit_duration = new_hours
                print("Attraction updated successfully!")
                attraction.print_attraction()
            elif confirm.lower() == "no":
                print("Change is not made")
                return
            else:
                print("Invalid confirmation!")
    except ValueError:
        print("Invalid input! Please enter a valid number.")

# Task 6: Remove an attraction
def remove_attraction(attraction_id):
    for i in range(len(attraction_db)):
        if attraction_id == attraction_db[i].attraction_id:
            confirm = input("Are you sure you want to delete? (Yes/No): ")
            if confirm.lower() == "yes":
                attraction_db.pop(i)
                print(f"Attraction {attraction_id} is deleted!")
                print()
                return            
            elif confirm.lower() == "no":
                print(f"Attraction {attraction_id} was not deleted!")
                print()
                return
            else:
                print("Invalid confirmation!")
                print()
                return
            
    print(f"Attraction {attraction_id} not found!")
    print()

def restore_attraction_id():
    global next_attraction_id
    highest_id = 0
    for i in range(len(attraction_db)):
        if attraction_db[i].attraction_id > highest_id:
            highest_id = attraction_db[i].attraction_id
    next_attraction_id = highest_id + 1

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
                destination_id = int(input("Enter a destination ID: "))
                attraction = input("Enter an attraction: ")
                city = input("Enter a city: ")
                category = input("Enter a category: ")
                hour = int(input("Enter a visit duration in hours: "))
                add_attraction(destination_id, attraction, city, category, hour)
            elif choice == 2:
                list_attractions()
            elif choice == 3:
                name = input("Enter a name to search any attraction: ")
                find_attractions(name)
            elif choice == 4:
                attraction_id = int(input("Enter a specific id to search for an attraction: "))
                found = find_attraction_by_id(attraction_id)
                if found is not None:
                    found.print_attraction()
                else:
                    print("Attraction not found!")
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