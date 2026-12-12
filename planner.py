from database import attraction_db
from itinerary import find_itinerary_by_id

def get_attractions_by_destination(destination_id):
    matching_attractions = []
    for i in range(len(attraction_db)):
        if destination_id == attraction_db[i].destination_id:
            matched_a = attraction_db[i]
            matching_attractions.append(matched_a)

    return matching_attractions

def create_empty_schedule(trip_duration):
    schedule = {}
    for i in range(trip_duration):
        schedule[i+1] = []
    return schedule

def generate_itinerary(destination_id, trip_duration, max_daily_hours=6):
    attractions = get_attractions_by_destination(destination_id)
    schedule = create_empty_schedule(trip_duration)

    current_day = 1
    used_hours = 0

    for i in range(len(attractions)):
        duration = attractions[i].visit_duration

        # Skip attractions that exceed the daily time limit
        if duration > max_daily_hours:
            continue

        # Stop when there are no remaining days
        if current_day > trip_duration:
            break

        # Check whether the attraction fits into the current day
        if used_hours + duration <= max_daily_hours:
            schedule[current_day].append(attractions[i])
            used_hours += duration

        # Otherwise, move to the next day
        else:
            current_day += 1
            used_hours = 0

            # Check whether another day is available
            if current_day <= trip_duration:
                schedule[current_day].append(attractions[i])
                used_hours += duration
            else:
                break

    return schedule

def generate_greedy_itinerary(destination_id, trip_duration, preferences=None, max_daily_hours=6):
    if preferences is None:
        preferences = []
    
    attractions = prioritize_attractions(destination_id, preferences)
    schedule = create_empty_schedule(trip_duration)

    daily_hours = {}
    
    for i in range(trip_duration):
        daily_hours[i+1] = 0
    
    for i in range(len(attractions)):
        duration = attractions[i].visit_duration
        
        if duration > max_daily_hours:
            continue
        
        for day in range(1, trip_duration + 1):
            if daily_hours[day] + duration <= max_daily_hours:
                schedule[day].append(attractions[i])
                daily_hours[day] += duration
                break

    return schedule

def display_schedule(schedule):
    for day in schedule:
        print(f"\nDay {day}")
        for attraction in schedule[day]:
            print(f"- {attraction.attraction_name} ({attraction.visit_duration} hours)")

def plan_trip(itinerary_id):
    itinerary = find_itinerary_by_id(itinerary_id)
    if itinerary is None:
        print("There is no itinerary!")
        return
    schedule = generate_greedy_itinerary(
        itinerary.destination_id, 
        itinerary.trip_duration,
        preferences = itinerary.preferences
    )
    display_schedule(schedule)

def calculate_heuristic_score(attraction, preferences):
    if attraction.category in preferences:
        return 10
    return 1

def prioritize_attractions(destination_id, preferences):
    attraction = get_attractions_by_destination(destination_id)
    result = sorted(
        attraction, 
        key = lambda x: calculate_heuristic_score(x, preferences), 
        reverse = True
    )
    return result