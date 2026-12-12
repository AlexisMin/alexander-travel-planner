import pytest
import destination
import attraction
import itinerary

from database import (
    destination_db,
    attraction_db,
    travel_itinerary_db
)


# Create temporary databases for each test
@pytest.fixture(autouse=True)
def setup_database(monkeypatch):
    destinations = []
    attractions = []
    itineraries = []

    monkeypatch.setattr(destination, "destination_db", destinations)
    monkeypatch.setattr(destination, "attraction_db", attractions)
    monkeypatch.setattr(destination, "travel_itinerary_db", itineraries)

    monkeypatch.setattr(attraction, "attraction_db", attractions)
    monkeypatch.setattr(itinerary, "travel_itinerary_db", itineraries)

    monkeypatch.setattr(destination, "next_destination_id", 1)
    monkeypatch.setattr(attraction, "next_attraction_id", 1)
    monkeypatch.setattr(itinerary, "next_itinerary_id", 1)

    destination.add_destination("Thailand", 150)


# DESTINATION TESTING

def test_add_destination():
    destination.add_destination("Cambodia", 100)

    result = destination.find_destination_by_id(2)

    assert result.country == "Cambodia"
    assert result.daily_budget == 100


def test_find_unknown_destination():
    assert destination.find_destination_by_id(999) is None


def test_update_destination(monkeypatch):
    inputs = iter(["1", "yes", "Thailand", "200"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    destination.update_destination()

    assert destination.find_destination_by_id(1).daily_budget == 200


def test_delete_destination(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "yes")

    destination.remove_destination("Thailand")

    assert destination.find_destination_by_id(1) is None


# ATTRACTION TESTING

def test_add_attraction():
    attraction.add_attraction(
        1, "Wat Pho", "Bangkok", "Religious", 2
    )

    result = attraction.find_attraction_by_id(1)

    assert result.attraction_name == "Wat Pho"
    assert result.destination_id == 1
    assert result.visit_duration == 2


def test_invalid_attraction_destination():
    attraction.add_attraction(
        999, "Wat Pho", "Bangkok", "Religious", 2
    )

    assert len(attraction.attraction_db) == 0


def test_invalid_visit_duration():
    attraction.add_attraction(
        1, "Wat Pho", "Bangkok", "Religious", 0
    )

    assert len(attraction.attraction_db) == 0


def test_update_attraction(monkeypatch):
    attraction.add_attraction(
        1, "Wat Pho", "Bangkok", "Religious", 2
    )

    inputs = iter([
        "1", "yes", "1", "Wat Pho",
        "Bangkok", "Religious", "3"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    attraction.update_attraction()

    assert attraction.find_attraction_by_id(1).visit_duration == 3


def test_delete_attraction(monkeypatch):
    attraction.add_attraction(
        1, "Wat Pho", "Bangkok", "Religious", 2
    )

    monkeypatch.setattr("builtins.input", lambda _: "yes")

    attraction.remove_attraction(1)

    assert attraction.find_attraction_by_id(1) is None


# TRAVEL ITINERARY TESTING

def test_add_itinerary():
    itinerary.add_itinerary("Alexander", 1, 5, ["Religious"])

    result = itinerary.find_itinerary_by_id(1)

    assert result.traveller_name == "Alexander"
    assert result.destination_id == 1
    assert result.trip_duration == 5
    assert result.preferences == ["Religious"]


def test_invalid_itinerary_destination():
    itinerary.add_itinerary("Alexander", 999, 5)

    assert len(itinerary.travel_itinerary_db) == 0


def test_invalid_trip_duration():
    itinerary.add_itinerary("Alexander", 1, 0)

    assert len(itinerary.travel_itinerary_db) == 0


def test_delete_itinerary(monkeypatch):
    itinerary.add_itinerary("Alexander", 1, 5)

    monkeypatch.setattr("builtins.input", lambda _: "yes")

    itinerary.remove_itinerary(1)

    assert itinerary.find_itinerary_by_id(1) is None


# REFERENTIAL INTEGRITY TESTING

def test_destination_linked_to_attraction():
    attraction.add_attraction(
        1, "Wat Pho", "Bangkok", "Religious", 2
    )

    destination.remove_destination("Thailand")

    assert destination.find_destination_by_id(1) is not None


def test_destination_linked_to_itinerary():
    itinerary.add_itinerary("Alexander", 1, 5)

    destination.remove_destination("Thailand")

    assert destination.find_destination_by_id(1) is not None