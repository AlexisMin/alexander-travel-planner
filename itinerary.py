from models import TravelItinerary
from destination import find_destination_by_id

travel_itinerary_db = []
next_itinerary_id = 1


# Task 1: Add an itinerary
def add_itinerary(traveller_name, destination_id, trip_duration):
    global next_itinerary_id

    if (find_destination_by_id(destination_id) and trip_duration >= 1):
        new_travel_itinerary = TravelItinerary(next_itinerary_id, traveller_name, destination_id, trip_duration)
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
def find_itineraries(term):
    pass


# Task 4: Find itinerary by ID
def find_itinerary_by_id(search_id):
    pass


# Task 5: Update itinerary by ID
def update_itinerary():
    pass


# Task 6: Remove an itinerary
def remove_itinerary():
    pass


# Menu setting for itinerary
def itinerary_menu():
    print("Itinerary Management - Coming Soon!")