# College Lab Equipment Manager

A simple Python project to manage equipment in a college laboratory. It helps keep track of available items, issue equipment to students and record returns.

## Features

- Add new equipment with an ID, name and quantity.
- View all equipment with total and available quantities.
- Issue equipment to a student.
- Check available stock before issuing equipment.
- Return issued equipment and update the stock.
- Search an issue record using its ID.
- View all issue records and their current status.
- Display a summary of total, available and issued items.
- Save records in a JSON file.
- Load saved records when the program starts.

## Project Structure

```text
oops-question-in-python/
│
├── college_lab_equipment_manager.py
├── README_college_lab_equipment_manager.md
└── lab_equipment_records.json
```

The JSON file is created automatically when the program saves records.

## Requirements

- Python 3.9 or later
- No extra Python packages are required.

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run this command:

```bash
py college_lab_equipment_manager.py
```

You can also use:

```bash
python college_lab_equipment_manager.py
```

## Menu Options

| Option | Action |
|---|---|
| 1 | Add equipment |
| 2 | View equipment |
| 3 | Issue equipment |
| 4 | Return equipment |
| 5 | Search issue record |
| 6 | View all issue records |
| 7 | View summary |
| 8 | Exit the program |

## Example

First, add an equipment item:

- Equipment ID: E101
- Equipment name: Keyboard
- Total quantity: 10

When 2 keyboards are issued to a student, the available quantity becomes 8. After the items are returned, the available quantity becomes 10 again.

## Classes Used

### Equipment
Stores the equipment ID, name, total quantity and available quantity.

### IssueRecord
Stores the issue ID, equipment ID, student name, quantity and issue status.

### LabEquipmentManager
Handles adding equipment, issuing and returning items, searching records, displaying summaries and saving data.

## OOP Concepts Practised

- **Class and Object:** Organising equipment and issue details.
- **Constructor:** Setting up object information with `__init__()`.
- **Instance Methods:** Performing actions using object data.
- **Lists:** Keeping equipment and issue records.
- **Conditions and Loops:** Handling menu choices and searching records.
- **Input Validation:** Checking IDs, names and quantities.
- **JSON File Handling:** Saving and loading records.

## Practice Challenge

Try adding an option to update the name of an existing equipment item.

---

**Project:** College Lab Equipment Manager  
**Language:** Python  
**Topic:** Object-Oriented Programming
