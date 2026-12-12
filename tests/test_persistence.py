import pytest
import persistence

from models import Destination, TravelItinerary, Attraction


@pytest.fixture
def temporary_database(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)

    destinations = [
        Destination(1, "Thailand", 150)
    ]

    itineraries = [
        TravelItinerary(1, "Alexander", 1, 5, ["Religious"])
    ]

    attractions = [
        Attraction(1, 1, "Wat Pho", "Bangkok", "Religious", 2)
    ]

    monkeypatch.setattr(persistence, "destination_db", destinations)
    monkeypatch.setattr(persistence, "travel_itinerary_db", itineraries)
    monkeypatch.setattr(persistence, "attraction_db", attractions)

    return destinations, itineraries, attractions


def test_save_data(temporary_database, tmp_path):
    persistence.save_data()

    assert (tmp_path / "data.json").exists()


def test_load_data(temporary_database):
    destinations, itineraries, attractions = temporary_database

    persistence.save_data()

    destinations.clear()
    itineraries.clear()
    attractions.clear()

    persistence.load_data()

    assert len(destinations) == 1
    assert len(itineraries) == 1
    assert len(attractions) == 1

    assert destinations[0].country == "Thailand"
    assert itineraries[0].preferences == ["Religious"]
    assert attractions[0].attraction_name == "Wat Pho"


def test_corrupted_json(temporary_database, tmp_path):
    (tmp_path / "data.json").write_text("Invalid JSON")

    with pytest.raises(SystemExit) as error:
        persistence.load_data()

    assert error.value.code == 1


def test_seed_data_fallback(temporary_database, tmp_path):
    persistence.save_data()

    (tmp_path / "data.json").rename(
        tmp_path / "seed_data.json"
    )

    persistence.load_data()

    assert len(persistence.destination_db) == 1
    assert (tmp_path / "data.json").exists()


def test_independent_seed_data(temporary_database, tmp_path):
    persistence.save_data()

    (tmp_path / "data.json").rename(
        tmp_path / "seed_data.json"
    )

    first = persistence.load_seed_data()
    second = persistence.load_seed_data()

    first[0][0].country = "Cambodia"
    first[1].clear()
    first[2].clear()

    assert second[0][0].country == "Thailand"
    assert len(second[1]) == 1
    assert len(second[2]) == 1