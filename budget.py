from itinerary import find_itinerary_by_id
from destination import find_destination_by_id

def budget_calculator(itinerary_id):
    try:
        itinerary = find_itinerary_by_id(itinerary_id)
        if itinerary is None:
            print(f"Itinerary {itinerary_id} not found!")
            return
        else:
            destination = find_destination_by_id(itinerary.destination_id)
            return destination.daily_budget * itinerary.trip_duration
    except ValueError:
        print("Invalid input! Please enter a valid number.")
