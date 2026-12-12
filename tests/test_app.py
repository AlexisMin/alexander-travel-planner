from streamlit.testing.v1 import AppTest
from pathlib import Path
import pytest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


@pytest.fixture
def app():
    return AppTest.from_file(
        APP_PATH, default_timeout=15
    ).run()


def test_app_startup(app):
    assert not app.exception
    assert app.radio[0].value == "Home"


@pytest.mark.parametrize("page", [
    "Destination Management",
    "Attraction Management",
    "Travel Itinerary Management",
    "Budget Calculator",
    "Personalized Itinerary Generator"
])
def test_navigation(app, page):
    app.sidebar.radio[0].set_value(page).run()

    assert not app.exception


def test_add_destination(app):
    app.sidebar.radio[0].set_value(
        "Destination Management"
    ).run()

    app.text_input[0].set_value("Cambodia")
    app.number_input[0].set_value(100.0)

    next(
        b for b in app.button
        if b.label == "Add Destination"
    ).click().run()

    destinations = app.session_state["travel_data"][0]

    assert not app.exception
    assert any(d.country == "Cambodia" for d in destinations)


def test_session_isolation(app):
    second_app = AppTest.from_file(
        APP_PATH, default_timeout=15
    ).run()

    app.sidebar.radio[0].set_value(
        "Destination Management"
    ).run()

    app.text_input[0].set_value("Cambodia")
    app.number_input[0].set_value(100.0)

    next(
        b for b in app.button
        if b.label == "Add Destination"
    ).click().run()

    second_app.run()

    first_destinations = app.session_state["travel_data"][0]
    second_destinations = second_app.session_state["travel_data"][0]

    assert not app.exception
    assert not second_app.exception

    assert any(
        d.country == "Cambodia" for d in first_destinations
    )

    assert not any(
        d.country == "Cambodia" for d in second_destinations
    )