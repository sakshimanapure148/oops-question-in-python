# College Assignment Deadline Manager

A simple Python command-line application to organize college assignments, track deadlines, and monitor completion status.

## Features

- Add assignments with a title, subject, due date, and priority.
- View all assignments sorted by due date.
- Filter and view pending assignments.
- Update an assignment as Pending, In Progress, or Completed.
- Delete an assignment when it is no longer needed.
- Check days remaining, due-today reminders, and overdue labels.
- View a summary with total, pending, in-progress, completed, and overdue counts.
- Save assignment data in a local JSON file so it remains available after closing the program.
- Validate dates, menu choices, priorities, and assignment numbers.

## Concepts Used

- Classes and objects
- Constructors and instance methods
- Class methods
- Lists and list comprehensions
- Sorting with a key function
- Date and time handling
- File handling with JSON
- Exception handling
- Conditional statements and loops

## Requirements

- Python 3.8 or later
- No external packages required

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python college_assignment_deadline_manager.py
```

On Windows, you can also use:

```bash
py college_assignment_deadline_manager.py
```

## Menu

| Option | Action |
|---|---|
| 1 | Add assignment |
| 2 | View all assignments |
| 3 | View pending assignments |
| 4 | Update assignment status |
| 5 | Delete assignment |
| 6 | View assignment summary |
| 7 | Exit |

## Data Storage

The program creates `assignments.json` in the current working directory when assignments are saved. Keep this file if you want to retain your assignment records. If it is deleted, the application starts with an empty list.

## Date and Status Rules

- Enter due dates in `YYYY-MM-DD` format, for example `2027-01-15`.
- Priority must be `Low`, `Medium`, or `High`.
- Status must be `Pending`, `In Progress`, or `Completed`.
- Overdue counts exclude completed assignments.

## Project File

- `college_assignment_deadline_manager.py` — application source code.
- `README_college_assignment_deadline_manager.md` — project documentation.
- `assignments.json` — generated data file (created when records are saved).

## Learning Goal

This project provides practice in building a small real-world application with Python OOP, validating user input, handling dates, and storing data in a file.
