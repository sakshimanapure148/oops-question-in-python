# Skill Learning Progress Tracker

A menu-based Python project to organise skills, set learning goals and record practice sessions. It now includes period reports, session editing and CSV export.

## Features

- Add skills with learning goals in hours.
- Record practice duration, topic and date.
- View skill-wise progress and practice history.
- Update goals and remove skills with confirmation.
- Edit or delete an individual practice session.
- View overall, current-week and current-month summaries.
- Export practice history to a CSV spreadsheet.
- Save and load records automatically using JSON.

## How to Run

Make sure Python 3 is installed. Open a terminal in this folder:

```bash
py skill_learning_progress_tracker.py
```

No third-party packages are required.

## Menu Options

| Option | Action |
|---|---|
| 1 | Add a skill |
| 2 | Record practice |
| 3 | View all skills |
| 4 | Search skill and view history |
| 5 | Update learning goal |
| 6 | Remove a skill |
| 7 | Overall learning summary |
| 8 | This week's report (Monday to Sunday) |
| 9 | This month's report |
| 10 | Edit a practice session |
| 11 | Delete a practice session |
| 12 | Export practice history to CSV |
| 13 | Save and exit |

## Reports and Export

Weekly and monthly reports total the practice minutes recorded within the current calendar period. The CSV export creates `skill_learning_report.csv`, with one row for each practice session. It can be opened in spreadsheet software.

## Data Files

- `skill_learning_progress.json` stores skills, goals and practice history.
- `skill_learning_report.csv` is created when CSV export is selected.

Keep the JSON file to retain your records between runs. The CSV file is an export and does not replace the JSON data.

## Python Concepts Used

- **OOP:** Classes, objects, constructors, properties and class methods.
- **Collections:** Lists and dictionaries for skills and sessions.
- **Date handling:** `datetime` and `timedelta` for date validation and period reports.
- **File handling:** JSON persistence and CSV export.
- **Validation:** Checks for empty names, invalid goals, dates and session durations.
- **Exception handling:** Handles invalid input and file errors.
- **Functions and lambdas:** Keeps menu actions organised.

## Project Structure

```text
oops-question-in-python/
├── skill_learning_progress_tracker.py
├── README_skill_learning_progress_tracker.md
├── skill_learning_progress.json  (created when data is saved)
└── skill_learning_report.csv     (created during export)
```

## Current Scope

Practice sessions are entered manually. Weekly reports use Monday through Sunday, and monthly reports use the current calendar month. The CSV export includes session details; the JSON file remains the main saved record.

## Learning Outcome

This project practises building a useful menu-based application with Python OOP, date calculations, data validation, JSON storage and CSV reporting.
