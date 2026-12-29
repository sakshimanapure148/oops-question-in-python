# Job Interview Preparation Tracker

A menu-based Python OOP project to organise interview questions, track preparation status and plan revision dates. It is useful for preparing topics such as Python, OOP, SQL, HTML, CSS and Django.

## Features

- Add interview questions with a topic and difficulty level.
- View all saved questions.
- Search questions by topic or question text.
- Update preparation status: Not Started, Practising or Ready.
- Rate confidence from 1 to 5.
- Set an optional next revision date.
- View pending revision reminders.
- Check a preparation summary, topic count and average confidence.
- Export all questions to a CSV report.
- Save and reload records using JSON.

## Requirements

- Python 3
- No external packages

The project uses Python's built-in `json`, `csv`, `datetime` and `pathlib` modules.

## Run

Open a terminal in the repository folder:

```bash
py job_interview_preparation_tracker.py
```

You can also use:

```bash
python job_interview_preparation_tracker.py
```

## Menu

| Option | Action |
|---|---|
| 1 | Add an interview question |
| 2 | View all questions |
| 3 | Search by topic or question |
| 4 | Update status, confidence and revision date |
| 5 | View revision reminders due today or earlier |
| 6 | View preparation summary |
| 7 | Export questions to CSV |
| 8 | Save and exit |

## Example Record

```text
Topic: Python
Question: What is the difference between a list and a tuple?
Difficulty: Easy
Status: Practising
Confidence: 3/5
Revision date: 2026-12-30
```

## Files Created

| File | Purpose |
|---|---|
| `interview_prep_data.json` | Stores questions and preparation details between runs |
| `interview_prep_report.csv` | Exported report that can be opened in Excel |

Both files are created in the folder from which the program is run. Keep the JSON file to retain your records.

## Python Concepts Practised

- **Classes and objects:** `InterviewQuestion` stores one question; `InterviewPrepTracker` manages the collection.
- **Constructors:** Initialise question details.
- **Instance methods:** Update records and display information.
- **Class methods:** Rebuild question objects from saved dictionaries.
- **Lists and dictionaries:** Store and organise question records.
- **Loops and conditions:** Build the menu and calculate summaries.
- **Date handling:** Store revision dates and find pending revisions.
- **JSON file handling:** Save and load preparation data.
- **CSV file handling:** Export records for spreadsheet use.
- **Exception handling:** Handle invalid input and file errors.

## Validation

- Topic and question cannot be empty.
- Difficulty must be Easy, Medium or Hard.
- Status must be Not Started, Practising or Ready.
- Confidence must be between 1 and 5.
- Revision dates must use YYYY-MM-DD format.

---

**Project:** Job Interview Preparation Tracker  
**Repository:** [oops-question-in-python](https://github.com/sakshimanapure148/oops-question-in-python)  
**Author:** Sakshi Manapure
