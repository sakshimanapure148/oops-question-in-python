# Python OOP Practice & Mini-Projects

A hands-on collection of Python Object-Oriented Programming exercises and mini-projects by **Sakshi Manapure**. This repository documents consistent practice, from beginner-level classes and objects to practical systems using inheritance, encapsulation, polymorphism, composition and testing.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Focus](https://img.shields.io/badge/Focus-Python%20OOP-green)
![Projects](https://img.shields.io/badge/Projects-Ongoing-orange)

## Repository Highlights

- Beginner-friendly exercises for classes, objects, constructors and methods.
- Practical mini-projects with validation and exception handling.
- OOP design using inheritance, encapsulation, polymorphism and composition.
- A growing collection of daily coding exercises.
- Automated tests using Python's built-in `unittest` framework.

All projects are built with the Python standard library. No third-party packages are required.

## Quick Start

Clone the repository:

```bash
git clone https://github.com/sakshimanapure148/oops-question-in-python.git
cd oops-question-in-python
```

Check that Python is installed:

```bash
python --version
```

On Windows, `py --version` can be used. Python 3.9 or later is recommended.

Run an exercise:

```bash
python travel_planner.py
```

On Windows:

```bash
py travel_planner.py
```

Replace the filename with any exercise from the file guide below.

## Complete File Guide

| File | Main classes | What you will practise |
|---|---|---|
| [`campus_lost_and_found_manager.py`](campus_lost_and_found_manager.py) | `LostFoundItem`, `CampusLostAndFound` | Menu-driven lost-and-found manager with automatic IDs, searching, claiming, closing, location updates, filters, dashboard and JSON file storage. |
| [`laptop_class.py`](laptop_class.py) | `Laptop` | Classes, objects, constructors and object attributes. |
| [`calculator.py`](calculator.py) | `Calculator` | Instance methods, arithmetic, validation and division-by-zero handling. |
| [`employee_annual_salary_calculator.py`](employee_annual_salary_calculator.py) | `Employee` | Employee details, salary validation and annual salary calculation. |
| [`product_price_calculator.py`](product_price_calculator.py) | `Product` | Attributes, price and quantity validation, and total-price calculation. |
| [`vehicle_inheritance_polymorphism.py`](vehicle_inheritance_polymorphism.py) | `Vehicle` and child classes | Inheritance, `super()`, method overriding and polymorphism. |
| [`course_registration_system.py`](course_registration_system.py) | `Student`, `Course` | Object interaction, enrolment, duplicate prevention and capacity validation. |
| [`event_ticket_booking_system.py`](event_ticket_booking_system.py) | `Event`, `TicketBooking` | Ticket booking, availability, total-price calculation and cancellation. |
| [`music_playlist_manager.py`](music_playlist_manager.py) | `Track`, `Playlist` | Playlist management, adding/removing tracks and duration calculation. |
| [`smart_plant_care_tracker.py`](smart_plant_care_tracker.py) | `Plant`, `PlantCareTracker` | Watering records, date validation and care reminders. |
| [`photography_equipment_rental_tracker.py`](photography_equipment_rental_tracker.py) | `Equipment`, `Camera`, `Tripod`, `RentalDesk` | Equipment rental, returns, composition and late fees. |
| [`parcel_delivery_tracking_system.py`](parcel_delivery_tracking_system.py) | `Parcel`, `ExpressParcel`, `FragileParcel`, `DeliveryHub` | Parcel tracking, shipping charges and polymorphism. |
| [`photo_album_organizer.py`](photo_album_organizer.py) | `Photo`, `PhotoAlbum` | Photo organization, tags, searching, formats and storage calculations. |
| [`community_garden_manager.py`](community_garden_manager.py) | `Plant`, `GardenPlot`, `GardenManager` | Garden management, composition and harvest tracking. |
| [`smart_home_energy_monitor_word_puzzle.py`](smart_home_energy_monitor_word_puzzle.py) | `SmartDevice`, `SmartLight`, `SmartFan`, `SmartHome`, `WordPuzzleGame` | Smart-device controls, energy estimates and an interactive word puzzle. |
| [`photo_video_portfolio_manager.py`](photo_video_portfolio_manager.py) | `MediaAsset`, `Photo`, `Video`, `PhotoAlbum`, `PortfolioLibrary` | Abstract classes, inheritance, composition, searching and sorting. |
| [`photography_contest_manager.py`](photography_contest_manager.py) | `PhotoEntry`, `Participant`, `PhotographyContest` | Photo submissions, score validation, category winners and leaderboard. |
| [`art_workshop_registration_manager.py`](art_workshop_registration_manager.py) | `Workshop`, `OnlineWorkshop`, `InPersonWorkshop`, `Participant`, `Registration`, `WorkshopManager` | Workshop registration, capacity, fee calculation and cancellation. |
| [`study_session_planner.py`](study_session_planner.py) | `StudyTopic`, `StudySession`, `StudyPlanner` | Study scheduling, time-conflict detection, session status and progress reports. |
| [`digital_art_commission_tracker.py`](digital_art_commission_tracker.py) | `Client`, `Commission`, `CommissionTracker` | Client details, adding commissions, updating status, displaying and searching commissions. |
| [`travel_planner.py`](travel_planner.py) | `Destination`, `Trip`, `TravelPlanner` | Adding trips, displaying travel plans, trip budgets and searching by trip ID. |
| [`cafe_visits.py`](cafe_visits.py) | `Cafe`, `CafeJournal` | Adding cafes, displaying cafe details, validating ratings and searching by cafe name. |\n| [`movie_ticket_booking_system.py`](movie_ticket_booking_system.py) | `Movie`, `Booking`, `Cinema` | Movie listings, seat availability, ticket booking, booking records and collection calculation. |
| [`daily_expense_tracker.py`](daily_expense_tracker.py) | `Expense`, `ExpenseTracker` | Adding expenses, displaying expense details and calculating the total amount. |
| [`subscription_manager.py`](subscription_manager.py) | `Subscription`, `StreamingSubscription`, `LearningSubscription`, `SubscriptionManager` | Subscription plans, inheritance, fee calculation, cancellation and polymorphism. |
| [`pet_care_appointment_manager.py`](pet_care_appointment_manager.py) | `Pet`, `Appointment`, `PetCareManager` | Pet details, appointment booking, date and fee validation, cancellation and appointment search. |
| [`home_service_booking_manager.py`](home_service_booking_manager.py) | `Service`, `Booking`, `BookingManager` | Add and remove services, book appointments, search bookings, change dates and time slots, update booking and payment status, and save records in a JSON file. |
| [`parcel_delivery_tracking_tests.py`](parcel_delivery_tracking_tests.py) | `ParcelTests` | Unit tests for parcel charges, validation, delivery status and duplicate IDs. |

## Daily OOP Projects

### 12 December 2026 — Home Service Booking System

**File:** [`home_service_booking_manager.py`](home_service_booking_manager.py)

A Python program to manage home service bookings.

**Features**
- Show available services such as cleaning, AC servicing, plumbing and electrical work.
- Add a new service, change its price or remove it.
- Book a service with customer name, mobile number and address.
- Choose a booking date and time slot.
- Get a booking ID after booking.
- Search using booking ID or mobile number.
- Change the date and time of a booking.
- Mark a booking as completed or cancelled.
- Mark payment as paid.
- View all bookings and a booking summary.
- Save records in a JSON file and load them when the program starts.
- Check mobile number, date, price and other details before saving.

**Python Topics:** classes, objects, methods, lists, dictionaries, loops, conditions, functions, JSON file handling and basic error handling.

**How to Run**

```bash
py home_service_booking_manager.py
```

**Practice Challenge:** Add a customer option to view only their own bookings.

### 12 December 2026 — Home Service Booking Manager

**File:** [`home_service_booking_manager.py`](home_service_booking_manager.py)

A small booking system for common home services, built with Python OOP.

**Features**
- Stores service names, prices and estimated duration.
- Includes sample home cleaning, AC servicing and plumbing services.
- Creates bookings with customer name, address and booking date.
- Generates a unique booking ID for each booking.
- Updates booking status to Booked, Completed or Cancelled.
- Displays all bookings and a summary of booking statuses.
- Calculates the total value of completed bookings.

**OOP Concepts Practised:** classes, objects, constructors, encapsulation, properties, composition, validation, exception handling, date handling and `Decimal` calculations.

**How to Run**

```bash
python home_service_booking_manager.py
```

On Windows:

```bash
py home_service_booking_manager.py
```

**Practice Challenge:** Add a search option to find bookings by customer name.

### 10 December 2026 — Campus Lost and Found Manager

**File:** [`campus_lost_and_found_manager.py`](campus_lost_and_found_manager.py)

A simple project to manage lost and found items on a college campus.

**What it can do**
- Add a lost or found item.
- Give every report a unique Item ID.
- View all reported items.
- Search by item name, category, location or reporter name.
- Mark a found item as claimed.
- Update the location of an open report.
- Close a report.
- Show a count of lost, found, open, claimed and closed reports.
- Save records in a JSON file and load them next time.

**Concepts Practised:** classes, objects, constructors, methods, lists, loops, if-else, functions and basic JSON file handling.

**Run on Windows**

```bash
py campus_lost_and_found_manager.py
```

**Practice Challenge:** Add an option to delete a report by Item ID.

### 9 December 2026 — Pet Care Appointment Manager

**File:** [`pet_care_appointment_manager.py`](pet_care_appointment_manager.py)

A simple pet clinic appointment system built with Python classes. It keeps pet and owner details together and helps manage clinic bookings.

**Features**
- Stores each pet's name, type and owner's name.
- Books appointments for services such as grooming and health check-ups.
- Validates pet details, service names, appointment dates and fees.
- Generates a unique appointment ID.
- Prevents the same pet from having two active appointments on the same date.
- Searches for appointments by appointment ID or owner name.
- Cancels appointments and reschedules active bookings.
- Prevents duplicate active appointments for the same pet on the same date.
- Displays all bookings and a summary of active and cancelled appointments.
- Calculates fees from active bookings only.

**OOP Concepts Practised:** classes, objects, constructors, class variables, object interaction, lists, static methods, searching, validation, exception handling and basic record management.

**How to Run**

```bash
python pet_care_appointment_manager.py
```

On Windows:

```bash
py pet_care_appointment_manager.py
```

**Practice Challenge:** Add an option to reschedule an appointment while checking that the new date does not conflict with another active booking.

### 7 December 2026 — Subscription Manager

**File:** [`subscription_manager.py`](subscription_manager.py)  
**Project documentation:** [`README_subscription_manager.md`](README_subscription_manager.md)

A small system for managing monthly streaming and learning subscriptions.

**Features**
- Adds streaming and learning subscription plans.
- Calculates plan fees, including optional add-ons.
- Cancels subscriptions by their ID.
- Displays subscription status and active monthly collection.
- Validates subscriber names, base prices and extra-screen values.

**OOP Concepts Practised:** inheritance, method overriding, polymorphism, composition, constructors, validation and object interaction.

**How to Run**

```bash
python subscription_manager.py
```

On Windows:

```bash
py subscription_manager.py
```

**Practice Challenge:** Add a search option to find a subscription by subscriber name.


### 1 December 2026 — Movie Ticket Booking System

**File:** [`movie_ticket_booking_system.py`](movie_ticket_booking_system.py)  
**Project documentation:** [`README_movie_ticket_booking.md`](README_movie_ticket_booking.md)

A beginner-friendly cinema booking project using Python OOP.

**Features**
- Displays available movies, show times, ticket prices and remaining seats.
- Takes customer name and number of seats.
- Checks invalid movie choices, empty names and seat availability.
- Generates a booking ID and displays the ticket.
- Shows all bookings and calculates total ticket collection.

**OOP Concepts Practised:** classes, objects, constructors, instance methods, class variables, lists, loops, conditions and input validation.

**How to Run**

```bash
python movie_ticket_booking_system.py
```

On Windows:

```bash
py movie_ticket_booking_system.py
```

**Practice Challenge:** Add a search option to find a booking using its booking ID.

### 30 November 2026 - Bus Travel Ticket Booking

**File:** [`bus_travel_ticket.py`](bus_travel_ticket.py)

A beginner-friendly Python OOP project for booking bus tickets between Mumbai and Delhi.

**Features**
- Stores passenger name, age and seat number.
- Stores journey details: starting city and destination.
- Supports Mumbai to Delhi and Delhi to Mumbai routes.
- Accepts ticket prices from Rs. 1,000 to Rs. 1,200 only.
- Generates a booking ID for each successful booking.
- Checks passenger details, valid routes, ticket prices and duplicate seat numbers.
- Searches for a ticket using the passenger name.
- Displays all booked tickets and total collection.

**OOP Concepts Practised:** classes, objects, constructors, instance methods, lists, loops, conditions and validation.

**How to Run**

```bash
python bus_travel_ticket.py
```

On Windows:

```bash
py bus_travel_ticket.py
```

**Sample Passenger and Ticket Details**

| Booking ID | Passenger | Age | Seat | Route | Price |
|---:|---|---:|---:|---|---:|
| 1 | Sakshi | 21 | 1 | Mumbai to Delhi | Rs. 1,100 |
| 2 | Aarav | 22 | 2 | Delhi to Mumbai | Rs. 1,200 |

**Practice Challenge:** Add a feature to cancel a ticket using its booking ID.

### 30 November 2026 - Daily Expense Tracker

**File:** [`daily_expense_tracker.py`](daily_expense_tracker.py)

- Creates expense objects with a title, category and amount.
- Adds expenses to a tracker and displays saved records.
- Calculates the total expense amount.

**Concepts:** classes, objects, constructors, methods, lists, loops and object interaction.

Run:

```bash
python daily_expense_tracker.py
```


### 29 November 2026 — Cafe Visit Journal

**File:** [`cafe_visits.py`](cafe_visits.py)

- Creates cafe objects with a name, city and rating.
- Adds cafes to a simple journal list.
- Checks that ratings are between 1 and 5.
- Displays all saved cafes.
- Searches for a cafe by name.

**Concepts:** classes, objects, constructors, methods, lists, if-else conditions, loops and basic validation.

Run:

```bash
python cafe_visits.py
```

### 28 November 2026 — Travel Planner

**File:** [`travel_planner.py`](travel_planner.py)

- Stores destination city and country.
- Creates trips with duration and budget.
- Adds trips to a travel planner.
- Displays all planned trips.
- Searches for a trip using its ID.

**Concepts:** classes, objects, constructors, methods, lists and object interaction.

Run:

```bash
python travel_planner.py
```

### 28 November 2026 — Digital Art Commission Tracker

**File:** [`digital_art_commission_tracker.py`](digital_art_commission_tracker.py)

- Stores client name and email details.
- Creates and adds digital art commissions.
- Displays all commission details.
- Updates the status of a commission.
- Searches for a commission using its ID.

**Concepts:** classes, objects, constructors, methods, lists and object interaction.

Run:

```bash
python digital_art_commission_tracker.py
```

### 26 November 2026 — Study Session Planner

**File:** [`study_session_planner.py`](study_session_planner.py)

- Creates and validates study topics.
- Schedules sessions and detects overlapping planned sessions.
- Tracks Planned, Completed and Skipped statuses.
- Stores revision notes and displays a study progress report.

**Concepts:** classes, composition, encapsulation, properties, validation, `datetime`, filtering and sorting.

Run:

```bash
python study_session_planner.py
```

### 24 November 2026 — Art Workshop Registration Manager

**File:** [`art_workshop_registration_manager.py`](art_workshop_registration_manager.py)

- Manages online and in-person workshops with different fee rules.
- Registers participants while checking capacity and duplicate entries.
- Calculates fees through overridden methods.
- Supports cancellation and registration reports.

**Concepts:** inheritance, encapsulation, polymorphism, composition, validation, `Decimal` and exception handling.

Run:

```bash
python art_workshop_registration_manager.py
```

### 22 November 2026 — Photography Contest Manager

**File:** [`photography_contest_manager.py`](photography_contest_manager.py)

- Registers contest participants and photo entries.
- Validates entry details and scores.
- Calculates average scores, category winners and a leaderboard.

**Concepts:** dataclasses, encapsulation, composition, validation, sorting and aggregation.

Run:

```bash
python photography_contest_manager.py
```

### 17 November 2026 — Photo & Video Portfolio Manager

**File:** [`photo_video_portfolio_manager.py`](photo_video_portfolio_manager.py)

Organizes photo and video assets into albums and a portfolio library.

**Concepts:** abstract base classes, inheritance, method overriding, composition, searching and sorting.

### 15 November 2026 — Smart Home Energy Monitor & Word Puzzle

**File:** [`smart_home_energy_monitor_word_puzzle.py`](smart_home_energy_monitor_word_puzzle.py)

Manages smart lights and fans, estimates energy use and includes an interactive word puzzle.

**Concepts:** inheritance, encapsulation, polymorphism, composition and validation.

### Earlier Practice Projects

| Date | Project | File |
|---|---|---|
| 14 Nov 2026 | Community Garden Manager | [`community_garden_manager.py`](community_garden_manager.py) |
| 12 Nov 2026 | Photo Album Organizer | [`photo_album_organizer.py`](photo_album_organizer.py) |
| 9 Nov 2026 | Parcel Delivery Tracking System | [`parcel_delivery_tracking_system.py`](parcel_delivery_tracking_system.py) |
| 8 Nov 2026 | Photography Equipment Rental Tracker | [`photography_equipment_rental_tracker.py`](photography_equipment_rental_tracker.py) |
| 4 Nov 2026 | Smart Plant Care Tracker | [`smart_plant_care_tracker.py`](smart_plant_care_tracker.py) |
| 3 Nov 2026 | Music Playlist Manager | [`music_playlist_manager.py`](music_playlist_manager.py) |

## Run Automated Tests

The repository currently includes a `unittest` test file for parcel tracking.

Run the test suite from the repository directory:

```bash
python -m unittest -v
```

On Windows:

```bash
py -m unittest -v
```

The parcel tests cover shipping charges, invalid weights, delivery-status rules, duplicate tracking IDs and collection totals.

## OOP Concepts Practised

| Concept | Meaning |
|---|---|
| Class and object | A class is a blueprint; an object is an instance of that class. |
| Constructor | `__init__()` initializes object data. |
| Instance method | A method that works with an object's data. |
| Encapsulation | Controls access to an object's internal state. |
| Inheritance | Lets a child class reuse and extend a parent class. |
| `super()` | Accesses methods or constructors from a parent class. |
| Method overriding | Lets a child class provide its own implementation. |
| Polymorphism | The same method call can behave differently for different objects. |
| Composition | Builds a larger object using other objects. |
| Property | Provides controlled access to attributes. |
| Validation | Checks values before accepting them. |
| Exception handling | Handles invalid operations with clear errors. |
| Unit testing | Checks expected program behaviour automatically. |

## Suggested Learning Roadmap

1. Start with `laptop_class.py` to understand classes, objects and constructors.
2. Practise methods and calculations using `calculator.py`, `employee_annual_salary_calculator.py` and `product_price_calculator.py`.
3. Learn inheritance and polymorphism with `vehicle_inheritance_polymorphism.py`.
4. Practise object interaction with the course and ticket projects.
5. Explore encapsulation and composition in the daily mini-projects.
6. Run the tests and add new test cases as you learn.

## How to Add a New Exercise

1. Create a separate, clearly named `.py` file.
2. Use meaningful class, method and variable names.
3. Validate inputs and handle expected errors.
4. Include a runnable example under `if __name__ == "__main__":`.
5. Add the file and its purpose to the **Complete File Guide**.
6. Add tests for important behaviour where appropriate.

## About the Author

**Sakshi Manapure**  
BCA Student | Aspiring Python Full Stack Developer

Interested in building projects with Python, Django, JavaScript and SQL.

- GitHub: [@sakshimanapure148](https://github.com/sakshimanapure148)
- Repository: [oops-question-in-python](https://github.com/sakshimanapure148/oops-question-in-python)

---

*Learning OOP one class, one object and one project at a time.*
