# College Lab Equipment Manager

A beginner-friendly Python project for managing a college laboratory. Use it to keep track of lab gear, lend equipment to students, record returns and check the current stock.

## What You Can Do

- **Add New Gear:** Enter an equipment ID, name and total quantity.
- **Explore Lab Gear:** View each item's total and available quantity.
- **Lend Equipment:** Issue available items to a student.
- **Take Returns:** Return an issued record and update the available stock.
- **Find an Issue Record:** Search using the issue ID.
- **View Issue History:** Check all issue records and their status.
- **Check the Lab Summary:** See equipment types, total items, available items, issued items and active issue records.
- **Keep Records Safe:** Save data in a JSON file and load it again when the program starts.

## Project Files

```text
oops-question-in-python/
│
├── college_lab_equipment_manager.py
├── README_college_lab_equipment_manager.md
└── lab_equipment_records.json   # Created automatically
```

The JSON file is created when the program first saves records. Keep it in the same folder as the Python file so saved information can be loaded next time.

## Requirements

- Python 3
- No extra packages are needed. The project uses Python's built-in `json` and `os` modules.

## Start the Lab Desk

Open the project folder in VS Code, open the terminal and run:

```bash
py college_lab_equipment_manager.py
```

If `py` does not work on your computer, try:

```bash
python college_lab_equipment_manager.py
```

## Menu Guide

| Option | What it does |
|---|---|
| 1 | Add equipment |
| 2 | Show equipment |
| 3 | Issue equipment |
| 4 | Return equipment |
| 5 | Search issue |
| 6 | Show all issue records |
| 7 | Show lab summary |
| 8 | Exit |

## Quick Example

Imagine the lab has 10 keyboards.

1. Add equipment with ID `E101`, name `Keyboard` and quantity `10`.
2. Issue 2 keyboards to a student using a new issue ID.
3. The available quantity becomes `8`.
4. Return that issue record.
5. The available quantity becomes `10` again.

The program checks the available quantity before issuing equipment, so it does not issue more items than the lab has.

## Classes in This Project

### `Equipment`
Stores the equipment ID, name, total quantity and available quantity. Its `show_details()` method displays the item's information.

### `Issue`
Stores the issue ID, equipment ID, student's name, quantity and issue status. Its `show_details()` method displays the issue record.

### `Lab`
Manages the equipment list and issue list. It handles adding, displaying, issuing, returning, searching, summaries and JSON file storage.

## Python Concepts Practised

- Classes and objects
- Constructor method: `__init__()`
- Instance methods
- Lists and loops
- If-else conditions
- User input and basic validation
- Searching records
- Reading and writing JSON data
- Working with files using `open()`

## Try This Next

Add a menu option that lets the lab staff update the name of an existing equipment item.

---

**Project:** College Lab Equipment Manager  
**Language:** Python  
**Topic:** Object-Oriented Programming
