# Alexander Travel & Tour

A Python-based travel planning application designed to help travellers manage destinations, explore attractions, estimate travel budgets and generate personalized travel itineraries based on their preferences.

## Features

- **Destination Management:** Add, search, update and delete travel destinations.
- **Attraction Management:** Manage tourist attractions by destination, category and visit duration.
- **Travel Itinerary Management:** Create and manage personalized travel plans.
- **Budget Calculator:** Estimate travel expenses based on daily budget and trip duration.
- **Personalized Itinerary Generator:** Generate schedules using heuristic scoring and greedy scheduling.
- **Data Persistence:** Store and retrieve console application data using JSON.
- **Web Interface:** Interactive graphical interface powered by Streamlit.
- **Session Isolation:** Independent data for each web application session.

## Technologies Used

- Python 3.12
- Streamlit
- JSON
- Pytest
- Git and GitHub

## Software Engineering Concepts

- Object-oriented programming (OOP)
- Modular programming
- CRUD operations
- Referential integrity
- Data persistence
- Heuristic scoring
- Greedy algorithms
- Automated software testing
- Session state management
- Version control

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AlexisMin/alexander-travel-planner.git
cd alexander-travel-planner
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment (Windows)

```cmd
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Web Application

```bash
python -m streamlit run app.py
```

### Console Application

```bash
python TravelPlanner.py
```

## Software Testing

The application has successfully passed 42 automated tests covering:

- CRUD operations
- Budget calculation
- JSON data persistence
- Itinerary scheduling
- Streamlit interface and navigation
- Session isolation

Run the test suite:

```bash
python -m pytest -v
```

## Current Limitations

- Web application changes are temporary and session-specific.
- Travel budgets are estimates rather than real-time prices.
- Travel distances and transportation times are not considered in itinerary scheduling.
- Destination and attraction information is maintained manually.
- The itinerary generator uses rule-based heuristic scoring rather than machine learning.

## Future Improvements

- Expanded destination and attraction database
- Improved itinerary scheduling
- Persistent user data storage
- Enhanced user experience
- Improvements based on user and developer feedback

## Author

**Min Htut Hein**

Bachelor of Computer Science  
Monash University Malaysia

Developed as a personal software engineering project to strengthen practical programming, problem-solving and software development skills.

The core architecture and backend functionality were primarily implemented by the author with AI-assisted guidance. Additional AI-assisted implementation support was used for the graphical interface, automated testing and code review.

## Project Status

- Version: 1.0
- Development: Completed
- Software Testing: Completed
- GitHub Publication: Completed
- Cloud Deployment: Completed

## Feedback

Feedback, bug reports and constructive suggestions are welcome through GitHub Issues.

## License

No open-source license has been assigned at this time.