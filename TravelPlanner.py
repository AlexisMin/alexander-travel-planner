# Classes

# Class 1: Destination
class Destination: 
    # Constructors to assign each variable
    def __init__(self, destination_id, country, daily_budget):
        self.destination_id = destination_id
        self.country = country
        self.daily_budget = daily_budget

    # A function to print details of a destination
    def print_destination(self):
        print("|-------------------|")
        print("|    Destination    |")
        print("|-------------------|")
        print(f"Destination ID: {self.destination_id}")
        print(f"Country: {self.country}")
        print(f"Daily Budget: ${self.daily_budget}")

# -------------------------------------------------------------------------------------------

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

# -------------------------------------------------------------------------------------------

# In-memory data storage
destination_db = []
travel_itinerary_db = []

# ID counters
next_destination_id = 1
next_itinerary_id = 1

# ---------------------------------------------------------------------------------------------

# A function to add destination
def add_destination(country, daily_budget):
    global next_destination_id
    new_destination = Destination(next_destination_id, country, daily_budget);
    destination_db.append(new_destination)
    print(f"{country} is added successfully! ID: {next_destination_id}")
    next_destination_id += 1
        
# A function to list destinations
def list_destinations():       
    if not destination_db:
        print("There is no destinations in the database!")
    else:
        for i in range(len(destination_db)):
            d = destination_db[i]
            d.print_destination()
            print()

# A function to search destinations by country name
def find_destinations(term):
    related_destination = []
    for i in range(len(destination_db)):
        if term in destination_db[i].country.lower(): 
            related_d = destination_db[i]
            related_destination.append(related_d) 
    if not related_destination:
        print(f"There is no match found for {term}!")
    else:
        for i in range(len(related_destination)):
            related_d = related_destination[i]
            related_d.print_destination()

# A function to remove a destination
def remove_destination(country):
    for i in range(len(destination_db)):
        if country.lower() == destination_db[i].country.lower():
            confirm = input("Are you sure to delete (Yes/No)? Enter here: ")
            if confirm.lower() == "yes":
                destination_db.pop(i)
                print(f"{country} is deleted!")
                return
            elif confirm.lower() == "No":
                print(f"{country} is not deleted yet!")
                return
            else:
                print("Invalid confirmation!")
                return
    print(f"Destination '{country}' was not found")

# A function to find a destination
def find_destination_by_id(search_id):
    for i in range(len(destination_db)):
        if search_id == destination_db[i].destination_id:
            found_d = destination_db[i]
            return found_d
    return None

def main():
    dst = Destination(1, "Thailand", 150);
    dst.print_destination();

    print()

    itn = TravelItinerary(1, "Alexis", 1, 5);
    itn.print_travel_itinerary();

if __name__ == "__main__":
    main()