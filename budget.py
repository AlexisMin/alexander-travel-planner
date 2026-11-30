from itinerary import add_itinerary, find_itinerary_by_id
from destination import add_destination, find_destination_by_id

def budget_calculator(itinerary_id):
    itinerary = find_itinerary_by_id(itinerary_id)
    if itinerary is None:
        print(f"Itinerary {itinerary_id} not found!")
        return
    else:
        destination = find_destination_by_id(itinerary.destination_id)
        return destination.daily_budget * itinerary.trip_duration


if __name__ == "__main__":
    # Create a sample destination
    add_destination("Thailand", 120)
    # Create a sample itinerary
    add_itinerary("Liu Yihe", 1, 5)
    # Create a budget_calculator and print the result
    budget = budget_calculator(1)
    print(budget)
    print(budget_calculator(999))

