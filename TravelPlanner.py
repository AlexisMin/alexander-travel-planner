
# ==========================================
# PST1 - Travel Planner
# Fragments 1.1 and 1.2
# ==========================================


# Class 1: Destination
class Destination:
    def __init__(self, destination_id, country, daily_budget):
        self.destination_id = destination_id
        self.country = country
        self.daily_budget = daily_budget

    def print_destination(self):
        print("|-------------------|")
        print("|    Destination    |")
        print("|-------------------|")
        print(f"Destination ID: {self.destination_id}")
        print(f"Country: {self.country}")
        print(f"Daily Budget: ${self.daily_budget:.2f}")


# Class 2: Travel Itinerary
class TravelItinerary:
    def __init__(self, itinerary_id, traveller_name, destination_id, trip_duration):
        self.itinerary_id = itinerary_id
        self.traveller_name = traveller_name
        self.destination_id = destination_id
        self.trip_duration = trip_duration

    def print_travel_itinerary(self):
        print("|------------------------|")
        print("|    Travel Itinerary    |")
        print("|------------------------|")
        print(f"Itinerary ID: {self.itinerary_id}")
        print(f"Traveller's Name: {self.traveller_name}")
        print(f"Destination ID: {self.destination_id}")
        print(f"Trip Duration: {self.trip_duration} days")


# ==========================================
# In-memory data storage
# ==========================================

destination_db = []
travel_itinerary_db = []

# ID counters
next_destination_id = 1
next_itinerary_id = 1


# ==========================================
# Fragment 1.2 - Core Helper Functions
# ==========================================

# Task 1: Add a destination
def add_destination(country, daily_budget):
    global next_destination_id

    new_destination = Destination(next_destination_id, country, daily_budget)
    destination_db.append(new_destination)

    print(f"{country} added successfully! ID: {next_destination_id}")

    next_destination_id += 1

    print()


# Task 2: List all destinations
def list_destinations():
    if not destination_db:
        print("There are no destinations in the database!")
        print()
    else:
        for i in range(len(destination_db)):
            d = destination_db[i]
            d.print_destination()
            print()


# Task 3: Search destinations by country name
def find_destinations(term):
    related_destination = []

    for i in range(len(destination_db)):
        if term.lower() in destination_db[i].country.lower():
            related_d = destination_db[i]
            related_destination.append(related_d)

    if not related_destination:
        print(f"There is no match found for {term}!")
    else:
        for i in range(len(related_destination)):
            related_d = related_destination[i]
            related_d.print_destination()
            print()


# Task 4: Find destination by ID
def find_destination_by_id(search_id):
    for i in range(len(destination_db)):
        if search_id == destination_db[i].destination_id:
            found_d = destination_db[i]
            return found_d

    return None

# Task 5: Update destination by ID
def update_destination():
    try:
        destination_id = int(input("Enter destination ID to search destination: "))
        destination = find_destination_by_id(destination_id)
        if not destination:
            print("Destination not found to update!")
            return None
        else:
            destination.print_destination()
            confirm = input("Do you want to change data? (Yes/No): ")
            if confirm.lower() == "yes":
                new_country = input("Enter a new country: ")
                new_budget = int(input("Enter a new daily budget: US$ "))
                destination.country = new_country
                destination.daily_budget = new_budget
                print("Destination updated successfully!")
                destination.print_destination()
            elif confirm.lower() == "no":
                print("Change is not made")
                return
            else: 
                print("Invalid confirmation!")
    except ValueError:
        print("Invalid input! Please enter a valid number.")

# Extra Feature: Remove a destination
def remove_destination(country):
    for i in range(len(destination_db)):
        if country.lower() == destination_db[i].country.lower():

            confirm = input("Are you sure you want to delete? (Yes/No): ")

            if confirm.lower() == "yes":
                destination_db.pop(i)
                print(f"{country} is deleted!")
                print()
                return

            elif confirm.lower() == "no":
                print(f"{country} was not deleted!")
                print()
                return

            else:
                print("Invalid confirmation!")
                print()
                return

    print(f"Destination '{country}' was not found!")
    print()

# ==========================================
# Main Menu Setting
# ==========================================
def display_menu():
    flag = True
    while flag:
        print("---------------------------------")
        print("|    Alexander Travel & Tour    |")
        print("---------------------------------")
        print("1. Create a new destination")
        print("2. List all destinations")
        print("3. Search destination(s) using a key term")
        print("4. Search a destination by ID")
        print("5. Delete a destination")
        print("6. Update a destination")
        print("7. Quit")
        print()
        
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                country = input("Enter a country: ")
                daily_budget = int(input("Enter a daily budget in USD: "))
                add_destination(country, daily_budget)
            elif choice == 2:
                list_destinations()
            elif choice == 3:
                term = input("Enter any term to search any destination: ")
                find_destinations(term)
            elif choice == 4:
                destination_id = int(input("Enter a specific id to search for a destination: "))
                found = find_destination_by_id(destination_id)
                if found is not None:
                    found.print_destination()
                else:
                    print("Destination not found!")
            elif choice == 5:
                country = input("Enter a country to remove from list: ")
                remove_destination(country)
            elif choice == 6:
                update_destination()
            elif choice == 7:
                print("Thanks for using Alexander Travel & Tour system!")
                print("See you soon :)")
                flag = False
            else: 
                print("Invalid choice!")
        except ValueError:
            print("Invalid input Please enter a valid number.")

# ==========================================
# Manual Testing
# ==========================================

def main():
    display_menu()


if __name__ == "__main__":
    main()