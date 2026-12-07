import json
import os
from models import Destination, TravelItinerary, Attraction
from database import destination_db, travel_itinerary_db, attraction_db

def save_data():
    destinations = []
    itineraries = []
    attractions = []

    for i in range(len(destination_db)):
        d = destination_db[i].to_dict()
        destinations.append(d)

    for i in range(len(travel_itinerary_db)):
        t = travel_itinerary_db[i].to_dict()
        itineraries.append(t)

    for i in range(len(attraction_db)):
        a = attraction_db[i].to_dict()
        attractions.append(a)

    data = {
        "destinations": destinations,
        "itineraries": itineraries,
        "attractions": attractions
    }

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

def load_data():
    if not os.path.exists("data.json"):
        return

    with open("data.json", "r") as file:
        data = json.load(file)

        destination_db.clear()
        travel_itinerary_db.clear()
        attraction_db.clear()

        for d in data["destinations"]:
            d = Destination(
                d["destination_id"],
                d["country"],
                d["daily_budget"]
            )
            destination_db.append(d)

        for i in data["itineraries"]:
            t = TravelItinerary(
                i["itinerary_id"],
                i["traveller_name"],
                i["destination_id"],
                i["trip_duration"]
            )
            travel_itinerary_db.append(t)

        for a in data["attractions"]:
            a = Attraction(
                a["attraction_id"],
                a["destination_id"],
                a["attraction_name"],
                a["city"],
                a["category"],
                a["visit_duration"]
            )
            attraction_db.append(a)

if __name__ == "__main__":
    load_data()
    load_data()

    print("Destinations:", len(destination_db))
    print("Itineraries:", len(travel_itinerary_db))
    print("Attractions:", len(attraction_db))