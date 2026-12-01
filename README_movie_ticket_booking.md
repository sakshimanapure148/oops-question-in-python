# Movie Ticket Booking System

A beginner-friendly Python mini-project that simulates a cinema ticket booking process using Object-Oriented Programming (OOP).

## Project File

- Main program: [`movie_ticket_booking_system.py`](movie_ticket_booking_system.py)

## Features

- Displays available movies, show times, ticket prices and remaining seats.
- Takes the customer's name and required number of seats.
- Checks the movie selection and validates customer input.
- Prevents bookings when the requested number of seats is unavailable.
- Generates a booking ID for every successful booking.
- Displays the booked ticket with customer and movie details.
- Shows all booking records.
- Calculates the total ticket collection.

## OOP Concepts Used

| Concept | How it is used |
|---|---|
| Classes and objects | Creates Movie, Booking and Cinema objects. |
| Constructor (`__init__`) | Initializes movie and booking details. |
| Instance methods | Displays movies, books tickets and calculates prices. |
| Class variable | Counts the bookings and assigns booking IDs. |
| Encapsulation through objects | Keeps related movie and booking information together. |
| Lists | Stores available movies and successful bookings. |
| Exception handling | Handles invalid number inputs with `try` and `except`. |

## Classes

- **Movie:** Stores the movie name, show time, ticket price and available seats.
- **Booking:** Stores customer and booking details, calculates the total price and displays the ticket.
- **Cinema:** Manages movie listings, ticket bookings, booking history and total collection.

## Requirements

- Python 3.9 or later
- No third-party libraries are required.

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run the program:

```bash
python movie_ticket_booking_system.py
```

On Windows, you can also use:

```bash
py movie_ticket_booking_system.py
```

## Menu Options

1. Show Movies
2. Book Ticket
3. View All Bookings
4. View Total Collection
5. Exit

Choose an option from the menu and follow the prompts. A ticket is created only when the entered details are valid and enough seats are available.

## Possible Improvements

- Add a search booking option using the booking ID.
- Add ticket cancellation and restore the available seats.
- Save booking records to a file so they remain available after the program closes.
- Allow users to choose seats.

---

**Author:** Sakshi Manapure  
**Learning focus:** Python, OOP and beginner-friendly project development.
