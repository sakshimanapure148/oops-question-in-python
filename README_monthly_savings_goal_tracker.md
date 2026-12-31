# Monthly Savings Goal Tracker

A simple Python OOP project to create savings goals, record deposits and check progress towards each target.

## Features

- Create a savings goal with a target amount and optional deadline.
- Record deposits against an existing goal.
- View saved amount, target amount, remaining amount and progress percentage.
- Display a summary of all goals.
- Delete a goal when it is no longer needed.
- Export goal details to a CSV report.
- Automatically save and load records using a JSON file.
- Validate amounts and prevent duplicate goal names.

## Requirements

- Python 3.9 or later
- No external packages required

## Run the Project

```bash
py monthly_savings_goal_tracker.py
```

You can also use `python monthly_savings_goal_tracker.py`.

## Menu Options

| Option | Action |
|---|---|
| 1 | Add a savings goal |
| 2 | Record a deposit |
| 3 | View all goals |
| 4 | View savings summary |
| 5 | Delete a goal |
| 6 | Export a CSV report |
| 7 | Exit the program |

## Example

```text
===== MONTHLY SAVINGS GOAL TRACKER =====
1. Add a savings goal
2. Record a deposit
3. View all goals
4. View savings summary
5. Delete a goal
6. Export report to CSV
7. Exit

Choose an option (1-7): 1
Enter goal name: New Laptop
Enter target amount (₹): 50000
Enter target month/date (or press Enter to skip): June 2027
Savings goal added successfully.
```

## Files Created

- `savings_goals.json` — stores savings goals and deposit totals.
- `savings_report.csv` — generated when the CSV export option is selected.

Both files are created in the same folder as the Python program.

## Python Concepts Practised

- Classes and objects
- Constructors and instance methods
- Properties
- Class methods
- Lists and dictionaries
- Loops and conditional statements
- Functions and input validation
- Exception handling
- JSON file handling
- CSV export
- Working with `pathlib`

## Project Structure

```text
oops-question-in-python/
├── monthly_savings_goal_tracker.py
└── README_monthly_savings_goal_tracker.md
```

## Learning Outcome

This project gives practice in using classes to manage related information, validating user input, updating records and saving data between program runs.
