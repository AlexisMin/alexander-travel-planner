class Destination: 
    def __init__(self, destination_id, country, daily_budget):
        self.destination_id = destination_id
        self.country = country
        self.daily_budget = daily_budget

class TravelItinerary:
    def __init__(self, itinerary_id, traveller_name, destination_id, trip_duration):
        self.itinerary_id = itinerary_id
        self.traveller_name = traveller_name
        self.destination_id = destination_id
        self.trip_duration = trip_duration

# In-memory data storage
destination_db = []
travel_itinerary_db = []

# ID counters
next_destination_id = 1
next_itinerary_id = 1

