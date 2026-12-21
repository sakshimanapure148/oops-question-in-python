# Python OOP Practice & Mini-Projects

A hands-on collection of Python Object-Oriented Programming exercises and mini-projects by **Sakshi Manapure**. This repository documents regular practice, from beginner-level classes and objects to practical systems using inheritance, encapsulation, polymorphism, composition and testing.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Focus](https://img.shields.io/badge/Focus-Python%20OOP-green)
![Projects](https://img.shields.io/badge/Projects-Ongoing-orange)

## Repository Highlights

- Beginner-friendly exercises for classes, objects, constructors and methods.
- Practical mini-projects with validation and exception handling.
- OOP design using inheritance, encapsulation, polymorphism and composition.
- Daily coding exercises with simple, readable code.
- File handling and automated tests using Python's built-in modules.

All projects use the Python standard library. No third-party packages are required.

## Quick Start

Clone the repository:

```bash
git clone https://github.com/sakshimanapure148/oops-question-in-python.git
cd oops-question-in-python
```

Check Python:

```bash
python --version
```

On Windows, use `py --version`.

Run the latest project:

```bash
py college_canteen_order_manager.py
```

## Complete File Guide

| [`college_canteen_order_manager.py`](college_canteen_order_manager.py) | `MenuItem`, `FoodOrder`, `CanteenManager` | Manage food menu, order tokens, stock, order status, cancellations and canteen sales. |

| File | Main classes | What you will practise |
|---|---|---|
| [`library_book_borrowing_manager.py`](library_book_borrowing_manager.py) | `Book`, `BorrowRecord`, `Library` | Add and search books, borrow and return copies, view records and save library data in JSON. |
| [`campus_event_volunteer_manager.py`](campus_event_volunteer_manager.py) | `Volunteer`, `EventShift`, `VolunteerManager` | Manage volunteer registration, work duties, shift assignments, attendance, discipline records and JSON storage. |
| [`college_lab_equipment_manager.py`](college_lab_equipment_manager.py) | `Equipment`, `IssueRecord`, `LabEquipmentManager` | Add lab equipment, issue and return items, search records, view summaries and save data in JSON. |
| [`home_service_booking_manager.py`](home_service_booking_manager.py) | `Service`, `Booking`, `BookingManager` | Manage services, appointments, time slots, booking status, payments and JSON records. |
| [`campus_lost_and_found_manager.py`](campus_lost_and_found_manager.py) | `LostFoundItem`, `CampusLostAndFound` | Report, search, claim and close lost-and-found items with JSON storage. |
| [`laptop_class.py`](laptop_class.py) | `Laptop` | Classes, objects, constructors and attributes. |
| [`calculator.py`](calculator.py) | `Calculator` | Methods, arithmetic and input validation. |
| [`employee_annual_salary_calculator.py`](employee_annual_salary_calculator.py) | `Employee` | Employee details and annual salary calculation. |
| [`product_price_calculator.py`](product_price_calculator.py) | `Product` | Attributes, price validation and total calculation. |
| [`vehicle_inheritance_polymorphism.py`](vehicle_inheritance_polymorphism.py) | `Vehicle` and child classes | Inheritance, `super()`, overriding and polymorphism. |
| [`course_registration_system.py`](course_registration_system.py) | `Student`, `Course` | Enrolment, duplicate prevention and capacity checks. |
| [`event_ticket_booking_system.py`](event_ticket_booking_system.py) | `Event`, `TicketBooking` | Ticket booking, availability and cancellation. |
| [`music_playlist_manager.py`](music_playlist_manager.py) | `Track`, `Playlist` | Playlist management and duration calculation. |
| [`smart_plant_care_tracker.py`](smart_plant_care_tracker.py) | `Plant`, `PlantCareTracker` | Watering records and care reminders. |
| [`photography_equipment_rental_tracker.py`](photography_equipment_rental_tracker.py) | `Equipment`, `Camera`, `Tripod`, `RentalDesk` | Equipment rental, returns and late fees. |
| [`parcel_delivery_tracking_system.py`](parcel_delivery_tracking_system.py) | `Parcel`, `ExpressParcel`, `FragileParcel`, `DeliveryHub` | Tracking, shipping charges and polymorphism. |
| [`photo_album_organizer.py`](photo_album_organizer.py) | `Photo`, `PhotoAlbum` | Organizing, tagging and searching photos. |
| [`community_garden_manager.py`](community_garden_manager.py) | `Plant`, `GardenPlot`, `GardenManager` | Garden management and composition. |
| [`photo_video_portfolio_manager.py`](photo_video_portfolio_manager.py) | `MediaAsset`, `Photo`, `Video`, `PhotoAlbum`, `PortfolioLibrary` | Abstract classes, inheritance and composition. |
| [`photography_contest_manager.py`](photography_contest_manager.py) | `PhotoEntry`, `Participant`, `PhotographyContest` | Submissions, scoring and leaderboards. |
| [`art_workshop_registration_manager.py`](art_workshop_registration_manager.py) | `Workshop`, `Participant`, `Registration` | Registration, capacity and fee calculation. |
| [`study_session_planner.py`](study_session_planner.py) | `StudyTopic`, `StudySession`, `StudyPlanner` | Study scheduling and progress reports. |
| [`digital_art_commission_tracker.py`](digital_art_commission_tracker.py) | `Client`, `Commission`, `CommissionTracker` | Managing and searching commissions. |
| [`travel_planner.py`](travel_planner.py) | `Destination`, `Trip`, `TravelPlanner` | Trip details, budgets and searching. |
| [`cafe_visits.py`](cafe_visits.py) | `Cafe`, `CafeJournal` | Cafe records, ratings and searching. |
| [`movie_ticket_booking_system.py`](movie_ticket_booking_system.py) | `Movie`, `Booking`, `Cinema` | Movie listings, seats and ticket bookings. |
| [`daily_expense_tracker.py`](daily_expense_tracker.py) | `Expense`, `ExpenseTracker` | Expense records and total calculation. |
| [`subscription_manager.py`](subscription_manager.py) | `Subscription`, `StreamingSubscription`, `LearningSubscription`, `SubscriptionManager` | Plans, inheritance, cancellation and polymorphism. |
| [`pet_care_appointment_manager.py`](pet_care_appointment_manager.py) | `Pet`, `Appointment`, `PetCareManager` | Pet appointments, validation and rescheduling. |

## Latest Project — 21 December 2026

### Internship Application Tracker

**File:** [`internship_application_tracker.py`](internship_application_tracker.py)

A simple menu-based project to keep track of internship and job applications in one place.

**Main Features**
- Add company name, job role, location and applied date.
- Give every application a unique tracking ID.
- View all saved applications in a clear table.
- Search applications by company name.
- Update application status: Applied, Assessment, Interview, Selected or Rejected.
- Save interview dates and follow-up notes.
- View a count of applications under each status.
- Save and load records using a JSON file.

**OOP Concepts Practised:** classes, objects, constructors, class attributes, instance methods, lists, searching, input validation, exception handling and JSON file handling.

**Run on Windows**

```bash
py internship_application_tracker.py
```

**Data File:** The program creates `internship_applications.json` in the same folder.

**Project Guide:** The main features and run command are listed above.

**Practice Challenge:** Add a reminder option to show applications that need a follow-up.

---

## Latest Project — 20 December 2026

### College Canteen Order Manager

**File:** [`college_canteen_order_manager.py`](college_canteen_order_manager.py)

A menu-based project to manage food items and customer orders in a college canteen.

**Main Features**
- Add food items with price and available stock.
- Place orders and generate a unique token number.
- Check stock before confirming an order.
- Search orders by token and view all orders.
- Update order status from Pending to Preparing, Ready and Collected.
- Cancel pending orders and return food items to stock.
- View sales from collected orders.
- Save and load menu and order records using JSON.

**OOP Concepts Practised:** classes, objects, constructors, methods, lists, dictionaries, validation and JSON file handling.

**Run on Windows**

```bash
py college_canteen_order_manager.py
```

**Data File:** The program creates `canteen_orders.json` in the same folder.

**Project Guide:** [`README_college_canteen_order_manager.md`](README_college_canteen_order_manager.md)

**Practice Challenge:** Add a feature to search food items by name and show only items that are in stock.

---

## Previous Project — 18 December 2026

### Library Book Borrowing Manager

**File:** [`library_book_borrowing_manager.py`](library_book_borrowing_manager.py)

A simple menu-based project for managing books in a library. It helps keep book details, available copies and member borrowing records organised.

**Main Features**
- Add books with unique IDs and check for duplicate entries.
- View book details, total copies, available copies and borrowed copies.
- Search books by title or author.
- Borrow books with a unique record ID and member name.
- Check stock before confirming a borrowing.
- Return books and update the available stock safely.
- Add extra copies to an existing book.
- View all borrowing records and search records by member name.
- View a summary of books, copies, active borrowings and returned records.
- Save data safely in JSON and load it when the program starts.
- Validate saved records and handle common input and file errors.

**OOP Concepts Practised:** classes, objects, constructors, instance methods, lists, loops, conditions, input validation, exception handling, JSON file handling and working with objects together.

**Run on Windows**

```bash
py library_book_borrowing_manager.py
```

**Data File:** The program creates `library_book_records.json` in the same folder to store book and borrowing information.

**Practice Challenge:** Add a feature to update a book's title or author.

---

## Daily OOP Projects

### Latest Project — 16 December 2026

**Campus Event Volunteer Manager**

This project helps organise volunteers for college events. It keeps volunteer details, event shifts and shift assignments in one place.

**Run the project:**

```bash
py campus_event_volunteer_manager.py
```

**Main work:** Add and search books, borrow and return copies, update stock, view member records and save library data in JSON format.

---

### 16 December 2026 — Campus Event Volunteer Manager

**File:** [`campus_event_volunteer_manager.py`](campus_event_volunteer_manager.py)

A menu-based system for the complete management of college event volunteers. Organise volunteer work duties, shift assignments, attendance and discipline records from one menu.

**Features**
- Register volunteers and maintain their contact details.
- Add event shifts with time slots and volunteer limits.
- Assign volunteers to event shifts and remove assignments when needed.
- Manage volunteer work duties, such as registration desk, stage support and crowd guidance.
- Mark attendance as Present, Absent or Late.
- Maintain discipline notes and teamwork records for each volunteer.
- View individual volunteer details and shift-wise work assignments.
- Prevent duplicate assignments and check shift capacity.
- Save and load volunteer, attendance and discipline records using JSON.
- Validate entries and handle common file errors.

**Concepts Practised:** classes, objects, constructors, encapsulation, methods, lists, dictionaries, input validation, exception handling and JSON file handling.

**Run on Windows**

```bash
py campus_event_volunteer_manager.py
```

**Data File:** The program creates `campus_event_volunteers.json` when records are saved.

**Practice Challenge:** Add a feature to search for a volunteer by name.


### 14 December 2026 — College Lab Equipment Manager

**File:** [`college_lab_equipment_manager.py`](college_lab_equipment_manager.py)

A menu-based program to keep track of equipment in a college computer or science lab.

**Features**
- Add equipment with a unique ID, name and quantity.
- View all equipment and its available quantity.
- Issue equipment to a student.
- Check stock before issuing items.
- Return issued equipment and update available quantity.
- Search an issue record by its ID.
- View all issue records.
- Display total, available and issued item counts.
- Save and load records using a JSON file.

**Concepts Practised:** classes, objects, constructors, methods, lists, loops, conditions, validation, JSON file handling and object interaction.

**Run on Windows**

```bash
py college_lab_equipment_manager.py
```

**Data File:** The program creates `lab_equipment_records.json` in the same folder when records are saved.

**Practice Challenge:** Add a feature to update the name of existing equipment.

### 12 December 2026 — Home Service Booking System

**File:** [`home_service_booking_manager.py`](home_service_booking_manager.py)

A menu-based program for managing home services and customer appointments. It supports service management, booking, rescheduling, searching, status updates, payment records and JSON storage.

**Run on Windows**

```bash
py home_service_booking_manager.py
```

### 10 December 2026 — Campus Lost and Found Manager

**File:** [`campus_lost_and_found_manager.py`](campus_lost_and_found_manager.py)

A college campus project to report, search, claim and close lost-and-found items. It uses classes, methods, validation and JSON storage.

**Run on Windows**

```bash
py campus_lost_and_found_manager.py
```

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
| Validation | Checks values before accepting them. |
| Exception handling | Handles invalid operations with clear errors. |

## How to Add a New Exercise

1. Create a separate, clearly named `.py` file.
2. Use meaningful class, method and variable names.
3. Validate inputs and handle expected errors.
4. Add a runnable example under `if __name__ == "__main__":`.
5. Add the file and its purpose to this README.
6. Add tests for important behaviour where appropriate.

## About

**Sakshi Manapure**  
BCA Student | Aspiring Python Full Stack Developer

Interested in building projects with Python, Django, JavaScript and SQL.

- GitHub: [@sakshimanapure148](https://github.com/sakshimanapure148)
- Repository: [oops-question-in-python](https://github.com/sakshimanapure148/oops-question-in-python)

---

*Learning OOP one class, one object and one project at a time.*
