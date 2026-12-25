# Personal Reading Challenge Tracker

A menu-based Python program to manage a personal book list and keep track of reading progress. Add books, record the pages you read, and view a summary of your reading activity.

## What This Program Can Do

- Add a book by entering its title and total page count.
- Stop empty book titles and page counts that are zero or less.
- Prevent the same book from being added more than once (case-insensitive title check).
- Display all books with their current page counts.
- Update the pages read for a selected book.
- Prevent page updates that are zero, negative, or greater than the book's remaining pages.
- Show a summary of books added, books completed, books in progress, and total pages read.
- Handle non-numeric menu inputs and page values.

## Python Concepts Used

- **Classes and Objects:** The `Book` class stores information about one book. The `ReadingChallenge` class manages the list of books.
- **Constructor (`__init__`):** Sets the starting values for a book and for the reading challenge.
- **Instance Methods:** Methods such as `add_book()`, `update_progress()`, `show_books()`, and `show_summary()` perform the program's tasks.
- **Lists and Loops:** Store books and go through them when displaying the list or calculating the summary.
- **条件als and Exception Handling:** Validate user choices and handle values that cannot be converted to numbers.

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the folder containing the file.
4. Run:

```bash
python personal_reading_challenge_tracker.py
```

## Menu Options

| Option | Action |
| --- | --- |
| 1 | Add a book |
| 2 | Update reading progress |
| 3 | View all books |
| 4 | View the reading summary |
| 5 | Exit the program |

## Example

Suppose you add a book with 200 pages and record that you have read 30 pages. The reading list will show:

```text
Book Title (30/200 pages)
```

The summary will include the total pages read:

```text
Total pages read: 30/200
```

## Main File

- `personal_reading_challenge_tracker.py` – Contains the `Book` and `ReadingChallenge` classes and the menu-driven program.

## Note

Reading progress is stored in the program while it is running. It is not saved to a file or database, so the list starts fresh when you run the program again.

This project is a practical way to practise Python classes, objects, methods, lists, loops, input validation, and exception handling.
