# Personal Reading Challenge Tracker

A simple, menu-based Python project for managing a personal book list and tracking reading progress. Add books, record the pages you read, and check your reading summary from one place.

## Project Overview

The tracker uses two classes to organise the work:
- `Book` stores the title, total pages, and pages read for one book.
- `ReadingChallenge` manages the collection of books and provides the menu features.

## Features

- Add a book with its title and total number of pages.
- View all books and their current reading progress.
- Update the pages read for a selected book.
- Calculate the percentage completed for an individual book.
- View the number of completed and in-progress books.
- Calculate the total pages read across the reading list.
- Prevent blank titles, duplicate titles, and invalid page values.
- Handle invalid number inputs without stopping the program.

## How the Program Works

1. Start the program and choose an option from the menu.
2. Add a book by entering its title and total page count.
3. Select the book number when you want to update its progress.
4. Enter how many pages you have read.
5. View your reading list or open the summary to check your progress.
6. Choose Exit when you are finished.

## Python Concepts Used

- **Classes and Objects:** `Book` and `ReadingChallenge` organise the program.
- **Constructor (`__init__`):** Sets the starting values for each object.
- **Instance Methods:** Methods such as `add_book()`, `update_progress()`, `show_books()`, and `show_summary()` perform specific tasks.
- **Lists:** Keep multiple book objects together.
- **Loops:** Display books and calculate summary details.
- **Conditional Statements:** Check menu choices and validate page progress.
- **Exception Handling:** Handle inputs that cannot be converted into numbers.

## Input Checks

The program checks that:
- A book title is not blank.
- Total pages are greater than zero.
- A book with the same title is not already in the list.
- Pages read are greater than zero.
- The updated page count does not go beyond the book's total pages.
- Menu selections and numeric inputs are valid.

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open a terminal in the folder containing the Python file.
4. Run this command:

```bash
python personal_reading_challenge_tracker.py
```

## Menu Options

| Option | Action |
| --- | --- |
| 1 | Add a book |
| 2 | Update reading progress |
| 3 | View all books |
| 4 | View challenge summary |
| 5 | Exit |

## Sample Output

For a book with 200 total pages, after recording 30 pages as read, the reading list displays:

```text
Book Title (30/200 pages)
```

The summary displays:

```text
Total pages read: 30/200
```

## Project Structure

```text
oops-question-in-python/
│
├── personal_reading_challenge_tracker.py
└── README_personal_reading_challenge_tracker.md
```

## Current Limitation

Reading progress is kept only while the program is running. The information is not saved to a file or database, so the list starts fresh when the program is started again.

## Ideas for Future Updates

- Save the reading list in a file.
- Add a search option to find a book by title.
- Allow users to remove a book.
- Add a reading goal for a week or a month.

These are possible improvements and are not part of the current code.

## Learning Outcome

This project is useful for practising Python OOP, object management, lists, loops, conditional statements, and input validation through a small practical program.
