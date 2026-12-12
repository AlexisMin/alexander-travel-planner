import json
import os
from models import Destination, TravelItinerary, Attraction
from database import destination_db, travel_itinerary_db, attraction_db
import destination
import itinerary
import attraction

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

def load_seed_data():
    with open("seed_data.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    destinations = [
        Destination(
            d["destination_id"],
            d["country"],
            d["daily_budget"]
        )
        for d in data["destinations"]
    ]

    itineraries = [
        TravelItinerary(
            i["itinerary_id"],
            i["traveller_name"],
            i["destination_id"],
            i["trip_duration"],
            i.get("preferences", [])
        )
        for i in data["itineraries"]
    ]

    attractions = [
        Attraction(
            a["attraction_id"],
            a["destination_id"],
            a["attraction_name"],
            a["city"],
            a["category"],
            a["visit_duration"]
        )
        for a in data["attractions"]
    ]

    return destinations, itineraries, attractions

def load_data():
    try:
        if os.path.exists("data.json"):
            filename = "data.json"
        elif os.path.exists("seed_data.json"):
            filename = "seed_data.json"
        else:
            return

        with open(filename, "r") as file:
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
                    i["trip_duration"],
                    i.get("preferences", [])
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

            if filename == "seed_data.json":
                save_data()
    except json.JSONDecodeError:
        print("File corrupted!")
        raise SystemExit(1)

if __name__ == "__main__":
    load_data()

    destination.restore_destination_id()
    itinerary.restore_itinerary_id()
    attraction.restore_attraction_id()

    print("Next destination ID:", destination.next_destination_id)
    print("Next itinerary ID:", itinerary.next_itinerary_id)
    print("Next attraction ID:", attraction.next_attraction_id)