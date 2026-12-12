import pytest
import budget

from models import Destination, TravelItinerary


@pytest.fixture
def sample_budget(monkeypatch):
    destination = Destination(1, "Thailand", 150)
    itinerary = TravelItinerary(1, "Alexander", 1, 5)

    monkeypatch.setattr(
        budget,
        "find_destination_by_id",
        lambda x: destination if x == 1 else None
    )

    monkeypatch.setattr(
        budget,
        "find_itinerary_by_id",
        lambda x: itinerary if x == 1 else None
    )

    return destination, itinerary


def test_budget_calculation(sample_budget, capsys):
    budget.budget_calculator(1)

    output = capsys.readouterr().out

    assert "Estimated total travel budget: US$ 750" in output


def test_single_day_budget(sample_budget, capsys):
    destination, itinerary = sample_budget

    itinerary.trip_duration = 1

    budget.budget_calculator(1)

    output = capsys.readouterr().out

    assert "Estimated total travel budget: US$ 150" in output


def test_updated_daily_budget(sample_budget, capsys):
    destination, itinerary = sample_budget

    destination.daily_budget = 200

    budget.budget_calculator(1)

    output = capsys.readouterr().out

    assert "Estimated total travel budget: US$ 1000" in output


def test_unknown_itinerary(sample_budget, capsys):
    budget.budget_calculator(999)

    output = capsys.readouterr().out

    assert "Itinerary 999 not found!" in output