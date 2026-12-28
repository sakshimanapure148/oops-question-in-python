# Skill Learning Progress Tracker

A practical Python OOP project for organising the skills you are learning. Set a target for each skill, record practice sessions and check how much progress you have made.

## What You Can Do

- Add skills such as Python, Django, HTML, CSS or JavaScript.
- Set a learning target in hours for each skill.
- Record the topic you practised, time spent and practice date.
- Check completed hours, remaining hours and progress percentage.
- Search a skill and view its complete practice history.
- Change a learning goal whenever your target changes.
- Edit or delete an incorrect practice entry.
- Remove a skill after confirmation.
- View an overall learning summary.
- Generate reports for the current week and month.
- Export practice history to a CSV file.

## Requirements

- Python 3
- No external Python packages

The project uses Python's built-in `json`, `csv`, `datetime`, `math` and `pathlib` modules.

## Run the Project

Open the terminal in the folder containing the Python file:

```bash
py skill_learning_progress_tracker.py
```

If `py` is not available, use:

```bash
python skill_learning_progress_tracker.py
```

## Menu Guide

| Option | What it does |
|---|---|
| 1 | Add a new skill and set its target hours |
| 2 | Record a practice session |
| 3 | Display all skills and their progress |
| 4 | Search for a skill and see its history |
| 5 | Update a skill's learning goal |
| 6 | Remove a skill after confirmation |
| 7 | Show the overall learning summary |
| 8 | Show this week's report (Monday to Sunday) |
| 9 | Show this month's report |
| 10 | Edit a saved practice session |
| 11 | Delete a saved practice session |
| 12 | Export practice history to CSV |
| 13 | View current and longest practice streaks |
| 14 | Generate a report for a custom date range |
| 13 | Save and exit |

## Example

Suppose you add Python with a target of 10 hours and record a 90-minute practice session.

```text
Skill: Python
Goal: 10.0 hours
Completed: 1.50 hours
Progress: 15.0%
Remaining: 8.50 hours
Sessions: 1
Status: In progress
```

The progress is calculated from the total practice minutes recorded for that skill.

## Practice Streak and Custom Reports

**Practice streak:** Counts consecutive calendar days with at least one recorded session across all skills. The current streak remains active if the latest practice was today or yesterday. The longest streak is calculated from all saved practice dates.

**Custom date report:** Select option 14 and enter a start and end date to view practice time for that range. The start date must not be after the end date.

## Reports and CSV Export

**Weekly report:** Includes sessions dated from Monday to Sunday of the current week.

**Monthly report:** Includes sessions dated within the current calendar month.

**CSV export:** Select option 12 to create `skill_learning_report.csv`. Each row contains a skill name, goal hours, practice date, topic and session duration. You can open this file in Excel or another spreadsheet application.

## How Data Is Saved

The project creates these files in the folder where you run the program:

| File | Purpose |
|---|---|
| `skill_learning_progress.json` | Main saved data: skills, goals and practice sessions |
| `skill_learning_report.csv` | Exported practice history |

Keep the JSON file if you want to continue with your saved records next time. The CSV file is a separate report and is not used to reload the tracker.

## Python Concepts Practised

- **Classes and objects:** `Skill` represents a skill; `SkillTracker` manages all skills.
- **Constructors:** Set up objects with their starting values.
- **Properties:** Calculate total minutes, completed hours and progress.
- **Class methods:** Rebuild objects from saved dictionary data.
- **Lists and dictionaries:** Store skills and practice sessions.
- **Loops and conditions:** Manage the menu and prepare reports.
- **Date handling:** Validate dates and filter weekly/monthly records.
- **JSON:** Save and load tracker information.
- **CSV:** Export practice history.
- **Exception handling:** Manage invalid input and file errors.

## Project Structure

```text
oops-question-in-python/
├── skill_learning_progress_tracker.py
├── README_skill_learning_progress_tracker.md
├── skill_learning_progress.json  # created when data is saved
└── skill_learning_report.csv     # created when CSV is exported
```

## Notes

- Practice time is entered manually; the program does not track activity in other applications.
- Future practice dates are not accepted.
- Progress is capped at 100%, even if recorded practice exceeds the goal.
- Removing a skill also removes its sessions from the tracker's saved data.
- The JSON file is the main record. Keep a backup if the learning history is important.

## Future Ideas

- Add a daily practice streak.
- Set separate weekly targets for each skill.
- Display a simple progress chart.
- Add a filter to view sessions by a custom date range.

---

**Project:** Skill Learning Progress Tracker  
**Repository:** [oops-question-in-python](https://github.com/sakshimanapure148/oops-question-in-python)  
**Author:** Sakshi Manapure
