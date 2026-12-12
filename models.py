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

    def to_dict(self):
        return {
            "destination_id": self.destination_id,
            "country": self.country,
            "daily_budget": self.daily_budget
        }


# Class 2: Travel Itinerary
class TravelItinerary:
    def __init__(self, itinerary_id, traveller_name, destination_id, trip_duration, preferences=None):
        self.itinerary_id = itinerary_id
        self.traveller_name = traveller_name
        self.destination_id = destination_id
        self.trip_duration = trip_duration

        if preferences is None:
            self.preferences = []
        else: 
            self.preferences = preferences 

    def print_travel_itinerary(self):
        print("|------------------------|")
        print("|    Travel Itinerary    |")
        print("|------------------------|")
        print(f"Itinerary ID: {self.itinerary_id}")
        print(f"Traveller's Name: {self.traveller_name}")
        print(f"Destination ID: {self.destination_id}")
        print(f"Trip Duration: {self.trip_duration} days")

        if not self.preferences:
            print("Preferences: No specified preferences")
        else:
            print(f"Preferences: {', '.join(self.preferences)}")

    def to_dict(self):
        return {
            "itinerary_id": self.itinerary_id,
            "traveller_name": self.traveller_name,
            "destination_id": self.destination_id,
            "trip_duration": self.trip_duration,
            "preferences": self.preferences
        }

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

    def to_dict(self):
        return {
            "attraction_id": self.attraction_id,
            "destination_id": self.destination_id,
            "attraction_name": self.attraction_name,
            "city": self.city,
            "category": self.category,
            "visit_duration": self.visit_duration
        }