# College Assignment Deadline Manager

A menu-driven Python application for managing college assignments in one place. Add assignment details, organize work by due date and priority, track progress, and review upcoming or overdue deadlines.

## Project Overview

The **College Assignment Deadline Manager** is a command-line project built with Python Object-Oriented Programming (OOP). It helps students maintain a simple record of their assignments and check their completion status without needing an external package or database.

Assignment records are stored locally in a JSON file, so they can be loaded again the next time the program starts.

## Features

- **Add assignments:** Save an assignment title, subject, due date, and priority.
- **View assignments:** Display saved assignments in due-date order.
- **View pending work:** Show only assignments whose status is Pending.
- **Track progress:** Change an assignment's status to Pending, In Progress, or Completed.
- **Delete records:** Remove an assignment from the saved list.
- **Deadline reminders:** See how many days remain, whether an assignment is due today, or how many days it is overdue.
- **Progress summary:** View total assignments, status-wise counts, overdue count, and completion percentage.
- **Automatic local storage:** Save and reload records using `assignments.json`.
- **Input checks:** Validate required text, date format, priority, menu selection, and assignment number.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic |
| OOP | Organizing assignment data and manager operations |
| JSON | Saving and loading assignment records |
| `datetime` | Validating dates and calculating remaining days |
| `pathlib` | Working with the data-file path |

## OOP Concepts Practised

- **Class and object:** `Assignment` represents one assignment; `AssignmentManager` manages the collection.
- **Constructor (`__init__`):** Initializes assignment details and manager data.
- **Instance methods:** Handle operations such as calculating days left and displaying or updating records.
- **Class method:** `from_dict()` creates an Assignment object from a saved dictionary.
- **Encapsulation through classes:** Keeps related data and operations organized.

Other Python concepts include lists, list comprehensions, sorting with a key, loops, conditional statements, file handling, JSON serialization, and exception handling.

## Requirements

- Python 3.8 or later
- No third-party libraries required

## Setup and Run

1. Clone or download this repository.
2. Open the project folder in VS Code or a terminal.
3. Run the following command:

```bash
python college_assignment_deadline_manager.py
```

On Windows, you can also run:

```bash
py college_assignment_deadline_manager.py
```

## Application Menu

| Option | Function |
|---|---|
| 1 | Add assignment |
| 2 | View all assignments |
| 3 | View pending assignments |
| 4 | Update assignment status |
| 5 | Delete assignment |
| 6 | View assignment summary |
| 7 | Exit the application |

## How to Enter Assignment Details

When adding an assignment, provide:

| Field | Example | Rule |
|---|---|---|
| Assignment title | Python OOP Project | Cannot be blank |
| Subject | Python | Cannot be blank |
| Due date | 2027-01-15 | Use `YYYY-MM-DD` |
| Priority | High | Low, Medium, or High |

The default priority is **Medium** if no priority is entered.

### Available Status Values

- **Pending** — Work has not been started.
- **In Progress** — Work is currently underway.
- **Completed** — Work has been finished.

## Deadline Tracking

The application compares each due date with the current date:

- A future deadline displays the number of days remaining.
- A deadline matching today's date displays a due-today reminder.
- A past deadline is marked overdue, with the number of days overdue.
- Completed assignments are not counted as overdue in the summary.

## Data Storage

The application uses a local file named `assignments.json`.

- The file is created when assignment data is first saved.
- Existing records are loaded when the application starts.
- Changes made through the application are saved after adding, updating, or deleting an assignment.
- Keep the JSON file in the working directory to retain your records between sessions.

If the JSON file is missing, the application starts with an empty assignment list. If saved data cannot be read, the program displays an error message and starts with an empty list.

## Project Structure

```text
oops-question-in-python/
│
├── college_assignment_deadline_manager.py
├── README_college_assignment_deadline_manager.md
└── assignments.json                 # Created when records are saved
```

## Current Scope

This is a local, single-user command-line application. It does not currently include a graphical interface, database integration, user accounts, notifications, or editing an assignment's title, subject, and due date after creation.

## Learning Outcome

This project provides hands-on practice in designing classes, managing collections of objects, validating user input, working with dates, handling exceptions, and saving structured data with JSON.

It is a useful beginner-to-intermediate exercise for strengthening Python OOP and problem-solving skills.
