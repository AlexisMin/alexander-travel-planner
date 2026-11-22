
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


# Task 2: List all destinations
def list_destinations():
    if not destination_db:
        print("There are no destinations in the database!")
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


# Extra Feature: Remove a destination
def remove_destination(country):
    for i in range(len(destination_db)):
        if country.lower() == destination_db[i].country.lower():

            confirm = input("Are you sure you want to delete? (Yes/No): ")

            if confirm.lower() == "yes":
                destination_db.pop(i)
                print(f"{country} is deleted!")
                return

            elif confirm.lower() == "no":
                print(f"{country} was not deleted!")
                return

            else:
                print("Invalid confirmation!")
                return

    print(f"Destination '{country}' was not found!")


# ==========================================
# Manual Testing
# ==========================================

def main():
    print("===== TRAVEL PLANNER =====")

    # Add destinations
    add_destination("Thailand", 150)
    add_destination("Japan", 200)
    add_destination("Cambodia", 80)

    print("\n===== ALL DESTINATIONS =====")
    list_destinations()

    print("\n===== SEARCH DESTINATIONS =====")
    find_destinations("THAI")

    print("\n===== FIND DESTINATION BY ID =====")
    found_d = find_destination_by_id(2)

    if found_d is not None:
        found_d.print_destination()
    else:
        print("Destination not found!")

    # Optional deletion test:
    remove_destination("Thailand")
    list_destinations()


if __name__ == "__main__":
    main()