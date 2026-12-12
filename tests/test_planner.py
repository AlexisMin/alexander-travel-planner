from models import Attraction
from planner import calculate_heuristic_score, create_empty_schedule
from planner import generate_greedy_itinerary
import pytest

def test_matching_preference():
    attraction = Attraction(
        1, 1, "Wat Pho", "Bangkok", "Religious", 2
    )

    assert calculate_heuristic_score(attraction, ["Religious"]) == 10


def test_non_matching_preference():
    attraction = Attraction(
        1, 1, "Wat Pho", "Bangkok", "Religious", 2
    )

    assert calculate_heuristic_score(attraction, ["Shopping"]) == 1


def test_empty_preferences():
    attraction = Attraction(
        1, 1, "Wat Pho", "Bangkok", "Religious", 2
    )

    assert calculate_heuristic_score(attraction, []) == 1


def test_create_empty_schedule():
    assert create_empty_schedule(3) == {
        1: [],
        2: [],
        3: []
    }

@pytest.fixture
def sample_attractions(monkeypatch):
    attractions = [
        Attraction(1, 1, "Grand Palace", "Bangkok", "Historical", 3),
        Attraction(2, 1, "Wat Pho", "Bangkok", "Religious", 2),
        Attraction(3, 1, "Siam Paragon", "Bangkok", "Shopping", 3),
        Attraction(4, 2, "Angkor Wat", "Siem Reap", "Religious", 4)
    ]

    monkeypatch.setattr("planner.attraction_db", attractions)

    return attractions


def test_destination_filtering(sample_attractions):
    schedule = generate_greedy_itinerary(1, 2)

    for day in schedule:
        for attraction in schedule[day]:
            assert attraction.destination_id == 1


def test_daily_hour_limit(sample_attractions):
    schedule = generate_greedy_itinerary(1, 2)

    for day in schedule:
        total_hours = sum(
            a.visit_duration for a in schedule[day]
        )

        assert total_hours <= 6


def test_preference_priority(sample_attractions):
    schedule = generate_greedy_itinerary(
        1, 2, preferences=["Shopping"]
    )

    assert schedule[1][0].attraction_name == "Siam Paragon"


def test_no_duplicate_attractions(sample_attractions):
    schedule = generate_greedy_itinerary(1, 3)

    ids = []

    for day in schedule:
        for attraction in schedule[day]:
            ids.append(attraction.attraction_id)

    assert len(ids) == len(set(ids))


def test_unknown_destination(sample_attractions):
    schedule = generate_greedy_itinerary(999, 2)

    assert schedule == {1: [], 2: []}


def test_all_attractions_scheduled(sample_attractions):
    schedule = generate_greedy_itinerary(1, 2)

    total = sum(len(schedule[day]) for day in schedule)

    assert total == 3