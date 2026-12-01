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

# Class 3: Attractions
class Attraction:
    def __init__(self, attraction_id, destination_id, attraction_name, city, category, visit_duration):
        self.attraction_id = attraction_id
        self.destination_id = destination_id
        self.attraction_name = attraction_name
        self.city = city
        self.category = category
        self.visit_duration = visit_duration

    def print_attraction(self):
        print("|------------------------|")
        print("|       Attraction       |")
        print("|------------------------|")
        print(f"Attraction ID: {self.attraction_id}")
        print(f"Destination ID: {self.destination_id}")
        print(f"Attraction: {self.attraction_name}")
        print(f"City: {self.city}")
        print(f"Travel Category: {self.category}")
        print(f"Visit Duration: {self.visit_duration} hours")