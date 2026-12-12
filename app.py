import streamlit as st
from models import Destination, TravelItinerary, Attraction
from persistence import load_seed_data
from planner import calculate_heuristic_score

st.set_page_config(
    page_title="Alexander Travel & Tour",
    page_icon="✈️",
    layout="wide"
)

# Each browser session receives its own independent database.
if "travel_data" not in st.session_state:
    st.session_state.travel_data = load_seed_data()

destination_db, travel_itinerary_db, attraction_db = st.session_state.travel_data


def find_destination_by_id(search_id):
    return next((d for d in destination_db if d.destination_id == search_id), None)


def find_itinerary_by_id(search_id):
    return next((t for t in travel_itinerary_db if t.itinerary_id == search_id), None)


def find_attraction_by_id(search_id):
    return next((a for a in attraction_db if a.attraction_id == search_id), None)


def next_id(records, field):
    return max((getattr(record, field) for record in records), default=0) + 1


def add_destination(country, daily_budget):
    destination_db.append(Destination(next_id(destination_db, "destination_id"), country, daily_budget))


def add_itinerary(name, destination_id, days, preferences):
    travel_itinerary_db.append(TravelItinerary(next_id(travel_itinerary_db, "itinerary_id"), name, destination_id, days, preferences))


def add_attraction(destination_id, name, city, category, hours):
    attraction_db.append(Attraction(next_id(attraction_db, "attraction_id"), destination_id, name, city, category, hours))


def generate_greedy_itinerary(destination_id, trip_duration, preferences=None, max_daily_hours=6):
    # Same preference scoring and first-fit scheduling, using session data only.
    preferences = preferences or []
    attractions = [a for a in attraction_db if a.destination_id == destination_id]
    attractions.sort(key=lambda a: calculate_heuristic_score(a, preferences), reverse=True)
    schedule = {day: [] for day in range(1, trip_duration + 1)}
    daily_hours = {day: 0 for day in schedule}
    for attraction in attractions:
        for day in schedule:
            if daily_hours[day] + attraction.visit_duration <= max_daily_hours:
                schedule[day].append(attraction)
                daily_hours[day] += attraction.visit_duration
                break
    return schedule

# Visual theme and shared display helpers
st.markdown("""
<style>
[data-testid="stSidebar"] {background: #102b46;}
[data-testid="stSidebar"] label, [data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {color: #f1f5f9 !important;}
[data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #102b46 !important;
}
.travel-hero {background: linear-gradient(120deg, #102b46, #087f83);
color: white; padding: 2rem; border-radius: 16px; margin-bottom: 1.5rem;}
.travel-hero h1, .travel-hero p {color: white;}
</style>
""", unsafe_allow_html=True)


def country_name(destination_id):
    destination = find_destination_by_id(destination_id)
    return destination.country if destination else "Unknown destination"


def save_and_refresh(message):
    st.session_state["notice"] = message
    st.rerun()


st.sidebar.title("✈ Alexander")
st.sidebar.caption("TRAVEL & TOUR")
st.sidebar.divider()
st.sidebar.info("Demo mode: changes are private to this session and are not permanently saved. A browser reload may reset your data.")
st.title("Alexander Travel & Tour")
st.caption("Your personal travel planner")
if "notice" in st.session_state:
    st.success(st.session_state.pop("notice"))

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Destination Management",
        "Attraction Management",
        "Travel Itinerary Management",
        "Budget Calculator",
        "Personalized Itinerary Generator"
    ]
)


if page == "Home":
    st.markdown("""
    <div class="travel-hero">
        <h1>Discover your next adventure</h1>
        <p>Explore destinations, estimate your budget and create a personalized travel itinerary.</p>
    </div>
    """, unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Destinations", len(destination_db))
    c2.metric("Attractions", len(attraction_db))
    c3.metric("Travel itineraries", len(travel_itinerary_db))
    st.subheader("Plan your journey")
    with st.container(border=True):
        st.markdown("**1. Explore destinations** — Browse countries and attractions.")
        st.markdown("**2. Create an itinerary** — Choose your destination, duration and interests.")
        st.markdown("**3. Calculate your budget** — Estimate your daily travel expenses.")
        st.markdown("**4. Generate your schedule** — Prioritize attractions matching your interests.")
    st.info("Choose a page from the sidebar to get started.")

elif page == "Destination Management":
    st.header("Destination Management")

    # Create an empty list
    destination = []

    # Loop through destination_db
    for i in range(len(destination_db)):
        # Convert each destination into a dictionary
        # using to_dict() and append it to the list
        d = destination_db[i]
        destination.append({"ID": d.destination_id, "Country": d.country,
                            "Daily budget (USD)": d.daily_budget})

    # Display the list using st.dataframe()
    st.dataframe(destination, hide_index=True, width="stretch")

    with st.expander("Add a New Destination"):

        with st.form("create_destination"):
            country = st.text_input("Country")

            daily_budget = st.number_input(
                "Daily Budget (USD)",
                min_value=1.0,
                step=1.0
            )

            if st.form_submit_button("Add Destination"):
                if not country.strip():
                    st.error("Please enter a country name.")
                elif any(d.country.lower() == country.strip().lower()
                         for d in destination_db):
                    st.error("Destination already exists!")
                else:

                    add_destination(country.strip(), daily_budget)
                    save_and_refresh("Destination added.")

    with st.expander("Update or Delete a Destination"):

        if destination_db:
            selected_id = st.selectbox(
                "Select a destination to manage",
                [d.destination_id for d in destination_db],
                format_func=lambda x: find_destination_by_id(x).country
            )

            selected_destination = find_destination_by_id(selected_id)

            with st.form(f"update_destination_{selected_id}"):
                new_country = st.text_input(
                    "Country",
                    value=selected_destination.country
                )

                new_budget = st.number_input(
                    "Daily Budget (USD)",
                    min_value=1.0,
                    value=float(selected_destination.daily_budget)
                )

                if st.form_submit_button("Update Destination"):
                    if not new_country.strip():
                        st.error("Please enter a country name.")

                    elif any(
                        d.country.lower() == new_country.strip().lower()
                        and d.destination_id != selected_id
                        for d in destination_db
                    ):
                        st.error("Destination already exists!")

                    else:
                        selected_destination.country = new_country.strip()
                        selected_destination.daily_budget = new_budget

                        save_and_refresh("Destination updated.")

            confirm_delete = st.checkbox("Confirm destination deletion", key=f"confirm_destination_{selected_id}")

            if st.button("Delete Destination", disabled=not confirm_delete):

                # Check whether the destination is linked to existing data
                has_itinerary = any(
                    t.destination_id == selected_id
                    for t in travel_itinerary_db
                )

                has_attraction = any(
                    a.destination_id == selected_id
                    for a in attraction_db
                )

                if has_itinerary or has_attraction:
                    st.error("Cannot delete a destination with linked itineraries or attractions.")
                else:
                    destination_db.remove(selected_destination)
                    save_and_refresh("Destination deleted.")

elif page == "Attraction Management":
    st.header("Attraction Management")

    categories = [
        "Historical", "Religious", "Shopping",
        "Nature", "Relaxation", "Sightseeing"
    ]

    # Display existing attractions
    attractions = []

    for i in range(len(attraction_db)):
        a = attraction_db[i]
        attractions.append({"ID": a.attraction_id, "Country": country_name(a.destination_id),
                            "Attraction": a.attraction_name, "City": a.city,
                            "Category": a.category, "Visit hours": a.visit_duration})

    st.dataframe(attractions, hide_index=True, width="stretch")

    # Create a new attraction
    with st.expander("Add a New Attraction"):

        if not destination_db:
            st.warning("No destinations available.")
        else:
            with st.form("create_attraction"):
                destination = st.selectbox(
                    "Destination",
                    destination_db,
                    format_func=lambda x: x.country
                )

                name = st.text_input("Attraction Name")
                city = st.text_input("City")
                category = st.selectbox("Category", categories)

                hours = st.number_input(
                    "Visit Duration (Hours)",
                    min_value=1,
                    step=1
                )

                if st.form_submit_button("Add Attraction"):
                    if not name.strip() or not city.strip():
                        st.error("Please enter an attraction name and city.")
                    else:


                        add_attraction(
                            destination.destination_id,
                            name.strip(),
                            city.strip(),
                            category,
                            hours
                        )

                        save_and_refresh("Attraction added.")

    # Update or delete an existing attraction
    with st.expander("Update or Delete an Attraction"):

        if attraction_db and destination_db:
            selected_id = st.selectbox(
                "Select an attraction to manage",
                [a.attraction_id for a in attraction_db],
                format_func=lambda x: (
                    f"{x} - {find_attraction_by_id(x).attraction_name}"
                )
            )

            attraction = find_attraction_by_id(selected_id)

            # Support existing categories from the console database
            update_categories = categories.copy()

            if attraction.category not in update_categories:
                update_categories.append(attraction.category)

            with st.form(f"update_attraction_{selected_id}"):

                destination_ids = [
                    d.destination_id for d in destination_db
                ]

                new_destination_id = st.selectbox(
                    "Destination",
                    destination_ids,
                    index=destination_ids.index(attraction.destination_id),
                    format_func=lambda x: find_destination_by_id(x).country
                )

                new_name = st.text_input(
                    "Attraction Name",
                    value=attraction.attraction_name
                )

                new_city = st.text_input(
                    "City",
                    value=attraction.city
                )

                new_category = st.selectbox(
                    "Category",
                    update_categories,
                    index=update_categories.index(attraction.category)
                )

                new_hours = st.number_input(
                    "Visit Duration (Hours)",
                    min_value=1,
                    value=int(attraction.visit_duration),
                    step=1
                )

                if st.form_submit_button("Update Attraction"):
                    if not new_name.strip() or not new_city.strip():
                        st.error("Please enter an attraction name and city.")
                    else:
                        attraction.destination_id = new_destination_id
                        attraction.attraction_name = new_name.strip()
                        attraction.city = new_city.strip()
                        attraction.category = new_category
                        attraction.visit_duration = new_hours

                        save_and_refresh("Attraction updated.")

            # Delete attraction
            confirm_delete = st.checkbox("Confirm attraction deletion", key=f"confirm_attraction_{selected_id}")

            if st.button("Delete Attraction", disabled=not confirm_delete):
                attraction_db.remove(attraction)
                save_and_refresh("Attraction deleted.")

        else:
            st.info("No attractions available to manage.")

elif page == "Travel Itinerary Management":
    st.header("Travel Itinerary Management")

    itineraries = []

    for i in range(len(travel_itinerary_db)):
        t = travel_itinerary_db[i]
        itineraries.append({"ID": t.itinerary_id, "Traveller": t.traveller_name,
                            "Country": country_name(t.destination_id), "Days": t.trip_duration,
                            "Preferences": ", ".join(t.preferences) or "None"})

    st.dataframe(itineraries, hide_index=True, width="stretch")

    with st.expander("Create a New Itinerary"):

        if not destination_db:
            st.warning("No destinations available.")
        else:
            with st.form("create_itinerary"):
                name = st.text_input("Traveller's Name")

                destination = st.selectbox(
                    "Destination",
                    destination_db,
                    format_func=lambda x: x.country
                )

                days = st.number_input(
                    "Trip Duration (Days)",
                    min_value=1,
                    step=1
                )

                preferences = st.multiselect(
                    "Travel Preferences",
                    ["Historical", "Religious", "Shopping",
                     "Nature", "Relaxation", "Sightseeing"]
                )

                submitted = st.form_submit_button("Create Itinerary")

                if submitted:
                    if not name.strip():
                        st.error("Please enter a traveller's name.")
                    else:


                        add_itinerary(
                            name.strip(),
                            destination.destination_id,
                            days,
                            preferences
                        )

                        save_and_refresh("Itinerary created.")

    with st.expander("Update or Delete an Itinerary"):

        if travel_itinerary_db:
            selected_id = st.selectbox(
                "Select an itinerary to manage",
                [t.itinerary_id for t in travel_itinerary_db],
                format_func=lambda x: f"{x} - {find_itinerary_by_id(x).traveller_name}"
            )

            itinerary = find_itinerary_by_id(selected_id)

            with st.form(f"update_itinerary_{selected_id}"):
                new_name = st.text_input(
                    "Traveller's Name",
                    value=itinerary.traveller_name
                )

                destination_ids = [d.destination_id for d in destination_db]

                new_destination_id = st.selectbox(
                    "Destination",
                    destination_ids,
                    index=destination_ids.index(itinerary.destination_id),
                    format_func=lambda x: find_destination_by_id(x).country
                )

                new_days = st.number_input(
                    "Trip Duration",
                    min_value=1,
                    value=itinerary.trip_duration,
                    step=1
                )

                new_preferences = st.multiselect(
                    "Travel Preferences",
                    ["Historical", "Religious", "Shopping",
                     "Nature", "Relaxation", "Sightseeing"],
                    default=itinerary.preferences
                )

                if st.form_submit_button("Update Itinerary"):
                    if not new_name.strip():
                        st.error("Please enter a traveller's name.")
                    else:
                        itinerary.traveller_name = new_name.strip()
                        itinerary.destination_id = new_destination_id
                        itinerary.trip_duration = new_days
                        itinerary.preferences = new_preferences

                        save_and_refresh("Itinerary updated.")

            confirm_delete = st.checkbox("Confirm itinerary deletion", key=f"confirm_itinerary_{selected_id}")

            if st.button("Delete Itinerary", disabled=not confirm_delete):
                travel_itinerary_db.remove(itinerary)
                save_and_refresh("Itinerary deleted.")

        else:
            st.info("No itineraries available to manage.")

elif page == "Budget Calculator":
    st.header("Travel Budget Calculator")

    if not travel_itinerary_db:
        st.warning("No itineraries available.")
    else:
        itinerary = st.selectbox(
            "Select a travel itinerary",
            travel_itinerary_db,
            format_func=lambda x: f"{x.itinerary_id} - {x.traveller_name}"
        )

        if st.button("Calculate Budget"):
            destination = find_destination_by_id(itinerary.destination_id)

            if destination:
                total_budget = destination.daily_budget * itinerary.trip_duration

                with st.container(border=True):
                    st.subheader(destination.country)
                    c1, c2, c3 = st.columns(3)
                    c1.metric("Trip duration", f"{itinerary.trip_duration} days")
                    c2.metric("Daily budget", f"USD {destination.daily_budget:,.2f}")
                    c3.metric("Estimated total", f"USD {total_budget:,.2f}")
                    st.caption("Estimate based on daily budget × trip duration.")
            else:
                st.error("Destination not found!")

elif page == "Personalized Itinerary Generator":
    st.header("Personalized Itinerary Generator")

    if not travel_itinerary_db:
        st.warning("No itineraries available.")
    else:
        itinerary = st.selectbox(
            "Select a travel itinerary",
            travel_itinerary_db,
            format_func=lambda x: f"{x.itinerary_id} - {x.traveller_name}"
        )

        st.write("Trip duration:", itinerary.trip_duration, "days")

        if itinerary.preferences:
            st.write("Preferences:", ", ".join(itinerary.preferences))
        else:
            st.write("No specified preferences")

        if st.button("Generate Itinerary"):
            schedule = generate_greedy_itinerary(
                itinerary.destination_id,
                itinerary.trip_duration,
                preferences=itinerary.preferences
            )

            st.success("Your personalized itinerary is ready!")
            for day in schedule:
                with st.container(border=True):
                    total_hours = sum(a.visit_duration for a in schedule[day])
                    st.subheader(f"Day {day} · {total_hours} hours")
                    if not schedule[day]:
                        st.info("Free day")
                    else:
                        for attraction in schedule[day]:
                            st.write(f"**{attraction.attraction_name}** — {attraction.city}")
                            st.caption(f"{attraction.category} · {attraction.visit_duration} hours")
                    st.caption("Travel time between attractions is not included.")
