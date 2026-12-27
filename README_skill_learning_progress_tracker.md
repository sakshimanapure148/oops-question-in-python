# Skill Learning Progress Tracker

A menu-based Python project for keeping track of skills, practice sessions and learning goals. Add the skills you are learning, record the time spent practising and check your progress whenever you need it.

## Features

- Add skills with a target number of learning hours.
- Record practice time in minutes and the topic covered.
- Save a practice date or use the current date.
- View progress percentage and remaining learning hours.
- Search a skill and review its practice history.
- Update a learning goal.
- Remove a skill from the tracker.
- View an overall learning summary.
- Save and load information automatically using a JSON file.

## How It Works

1. Add a skill, such as Python, Django or JavaScript.
2. Set a learning goal in hours.
3. Record each practice session with its duration and topic.
4. Open the skill list to see progress.
5. Search a skill to view its session history.
6. Use the summary to review total practice time and completed goals.

## Python Concepts Used

- **Classes and Objects:** `Skill` stores one skill and its sessions; `SkillTracker` manages the collection.
- **Constructor:** `__init__()` sets up each object.
- **Properties:** Calculate completed hours and progress when needed.
- **Instance Methods:** Add sessions, update goals and display information.
- **Class Method:** `from_dict()` rebuilds a skill from saved data.
- **Lists and Dictionaries:** Store skills and practice session details.
- **Loops and Conditions:** Handle menu choices and calculate summaries.
- **Exception Handling:** Handle invalid numbers, dates and file errors.
- **JSON and File Handling:** Keep records available after the program closes.
- **Date Handling:** Validate practice dates with Python's `datetime` module.

## How to Run

Make sure Python 3 is installed. Open a terminal in the project folder and run:

```bash
py skill_learning_progress_tracker.py
```

You can also use:

```bash
python skill_learning_progress_tracker.py
```

## Menu Options

| Option | Action |
|---|---|
| 1 | Add a skill |
| 2 | Record a practice session |
| 3 | View all skills |
| 4 | Search a skill and view its history |
| 5 | Update a learning goal |
| 6 | Remove a skill |
| 7 | View learning summary |
| 8 | Exit |

## Sample Progress

If a skill has a goal of 10 hours and you record 90 minutes of practice:

```text
Learning goal: 10.0 hours
Time completed: 1.50 hours
Progress: 15.0%
Hours remaining: 8.50
```

## Project Files

```text
oops-question-in-python/
├── skill_learning_progress_tracker.py
├── README_skill_learning_progress_tracker.md
└── skill_learning_progress.json  (created when data is saved)
```

## Data Storage

The program creates `skill_learning_progress.json` in the folder where it is run. Skill names, learning goals and practice sessions are saved there. Keep this JSON file if you want to retain your records.

## Current Scope

Progress is calculated from the total minutes recorded for each skill. The tracker does not automatically measure time spent on another application; practice sessions must be entered by the user.

## Possible Future Improvements

- Add weekly and monthly learning reports.
- Export a progress summary to CSV.
- Add reminders for regular practice.

These are ideas for later updates and are not included in the current version.

## Learning Outcome

This project gives practice with object-oriented programming, calculated properties, collections, date validation, JSON storage and building a menu-based Python application.
