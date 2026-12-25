# Personal Reading Challenge Tracker

A simple Python project to add books, record daily reading progress, and check how much of a reading goal is complete.

## Features

- Add a book with its total number of pages.
- Update the number of pages read.
- View all books in the reading list.
- Check completed and in-progress books.
- See total pages read in one summary.
- Prevent empty titles, duplicate books, and invalid page values.

## OOP Concepts Used

- **Class and Object:** `Book` and `ReadingChallenge` are used to organise the program.
- **Constructor:** `__init__()` sets up each book and the reading list.
- **Instance Methods:** Methods add books, update progress, and display details.
- **Encapsulation:** Each book keeps its own page count and updates it through a method.

## How to Run

1. Make sure Python 3 is installed.
2. Open a terminal in the project folder.
3. Run:

```bash
python personal_reading_challenge_tracker.py
```

## Menu

1. Add a book
2. Update reading progress
3. View all books
4. View challenge summary
5. Exit

## Example

If a book has 200 pages and you read 30 pages, the tracker shows:

```text
Pages read: 30/200
Progress: 15.0%
Pages remaining: 170
Status: In progress
```

## Project Files

- `personal_reading_challenge_tracker.py` – Main Python program.
- `README_personal_reading_challenge_tracker.md` – Project details and run steps.

This project is made for practising Python OOP with a small, practical example.
