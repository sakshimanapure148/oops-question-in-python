# Monthly Savings Goal Tracker

A menu-based Python OOP project for managing savings goals, recording deposits and following progress towards financial targets.

## Features

- Create goals with a target amount and optional deadline.
- Record deposits with the date and an optional note.
- View saved, target and remaining amounts with progress percentage.
- See whether each goal is completed or still in progress.
- Update a goal's target amount or deadline.
- Search goals by full name or part of a name.
- View the deposit history for an individual goal.
- Display an overall savings summary and deposit count.
- Delete a goal.
- Export goal details and deposit history into separate CSV reports.
- Automatically load and save goal records in JSON.
- Validate amounts and deadline format, and prevent duplicate goal names.

## Requirements

- Python 3.9 or later
- No external packages required

## Run the Project

```bash
py monthly_savings_goal_tracker.py
```

Or use `python monthly_savings_goal_tracker.py`.

## Menu Options

| Option | Action |
|---|---|
| 1 | Add a savings goal |
| 2 | Record a deposit |
| 3 | View all goals |
| 4 | View savings summary |
| 5 | Update a goal |
| 6 | Search goals |
| 7 | View deposit history |
| 8 | Delete a goal |
| 9 | Export goal report to CSV |
| 10 | Export deposit history to CSV |
| 11 | Exit |

## Example

```text
========== MONTHLY SAVINGS GOAL TRACKER ==========
1. Add a savings goal
2. Record a deposit
3. View all goals
4. View savings summary
5. Update a goal
6. Search goals
7. View deposit history
8. Delete a goal
9. Export goal report to CSV
10. Export deposit history to CSV
11. Exit

Choose an option (1-11): 1
Enter goal name: New Laptop
Enter target amount (₹): 50000
Enter deadline (YYYY-MM-DD) or press Enter to skip: 2027-06-30
Savings goal added successfully.
```

## Files Created

- `savings_goals.json` — stores goals and their deposit history.
- `savings_report.csv` — contains a summary of all savings goals.
- `savings_deposit_history.csv` — contains individual deposit entries.

CSV files are created when their matching export options are selected. The JSON data file is updated when goals or deposits change.

## Python Concepts Practised

- Classes, objects and constructors
- Properties and class methods
- Instance methods and object state
- Lists, dictionaries and list comprehensions
- Loops and conditional statements
- Functions and input validation
- Exception handling
- JSON file handling and safe file replacement
- CSV export with `csv.DictWriter`
- Date handling with `datetime`
- File paths with `pathlib`

## Project Structure

```text
oops-question-in-python/
├── monthly_savings_goal_tracker.py
└── README_monthly_savings_goal_tracker.md
```

## Learning Outcome

This project provides practice in designing classes, updating related records, maintaining deposit history, validating user input and storing data between program runs.
