# Personal Bill Payment Tracker

A command-line Python application for organising personal bills, monitoring due dates and maintaining payment records. The project uses object-oriented programming and saves information locally so records are available the next time the program runs.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Project](https://img.shields.io/badge/Project-Python%20OOP-green)
![Storage](https://img.shields.io/badge/Storage-JSON%20%7C%20CSV-orange)

## Project Overview

The Personal Bill Payment Tracker helps keep bill information in one place. Each bill has a unique ID, title, category, amount, due date and payment status. Paid bills also store the payment date and payment method.

## Features

### Bill management
- Add a bill with its title, category, amount, due date and optional note.
- Display all saved bills with their current status.
- Update bill details while keeping existing values when fields are left blank.
- Delete a bill using its unique ID.
- Search bills by title or category.

### Payment tracking
- Mark a pending bill as paid.
- Record the payment date automatically.
- Save a payment method such as Cash, UPI, Card or Bank.
- View paid and pending bills separately.
- Identify overdue bills using the due date.

### Reports and reminders
- View a summary of total, paid, pending and overdue amounts.
- View bills due within the next seven days.
- View category-wise total, paid and pending amounts.
- Display bills in due-date order.
- Export bill details to a CSV report.

### Data storage and validation
- Save records in a JSON file.
- Load saved records automatically when the application starts.
- Validate bill titles, categories, amounts, dates and bill IDs.
- Handle missing or invalid saved JSON data with an error message.

## Requirements

- Python 3.8 or later
- No third-party packages required

The project uses Python standard-library modules: `csv`, `json`, `datetime` and `pathlib`.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/sakshimanapure148/oops-question-in-python.git
cd oops-question-in-python
```

Run the project:

```bash
py personal_bill_payment_tracker.py
```

If the `py` command is not available, use:

```bash
python personal_bill_payment_tracker.py
```

## Application Menu

| Option | Action |
|---:|---|
| 1 | Add a bill |
| 2 | View all bills |
| 3 | Mark a bill as paid |
| 4 | Update a bill |
| 5 | Delete a bill |
| 6 | Search bills |
| 7 | View pending bills |
| 8 | View paid bills |
| 9 | View overdue bills |
| 10 | View payment summary |
| 11 | Export report to CSV |
| 12 | Exit |
| 13 | View bills due in the next 7 days |
| 14 | View category-wise summary |
| 15 | View bills sorted by due date |

## Example Record

| Field | Example |
|---|---|
| Bill ID | 1 |
| Bill title | Internet Bill |
| Category | Internet |
| Amount | ₹799.00 |
| Due date | 2027-01-10 |
| Status | Pending |
| Payment date | Not paid |
| Payment method | Not recorded |

*This is an example only. The program does not add this sample record automatically.*

## Files Created

| File | Purpose |
|---|---|
| `bill_records.json` | Stores bill records and payment details between program runs. |
| `bill_payment_report.csv` | Exported report containing bill details and overdue status. |

These files are created in the folder from which the program is run. The CSV report is generated when option 11 is selected.

## Python Concepts Practised

- **Classes and objects:** `Bill` represents a bill and `BillTracker` manages the collection.
- **Constructor:** `__init__()` sets up each bill's information.
- **Instance methods:** Add, update, delete and mark bills as paid.
- **Property:** `is_overdue` calculates whether an unpaid bill is overdue.
- **Class method:** `from_dict()` rebuilds a bill object from saved data.
- **Lists and dictionaries:** Store and organise bill records.
- **Date handling:** Compare due dates and record payment dates.
- **File handling:** Read and write JSON and CSV files.
- **Exception handling:** Manage invalid input and unreadable saved data.

## Testing Checklist

Try these cases after starting the program:

- Add a bill with a valid amount and date.
- Try entering an empty title or category.
- Search for a bill by its title and category.
- Mark a bill as paid and check its payment date.
- Try marking the same bill as paid again.
- Update a bill and leave one or more fields unchanged.
- Check pending, paid, overdue and upcoming bill lists.
- Export the CSV report and open it in a spreadsheet application.
- Exit and restart the program to confirm that records are saved.

## Author

**Sakshi Manapure**  
BCA Student | Python Full Stack Learner

- GitHub: [sakshimanapure148](https://github.com/sakshimanapure148)
- Repository: [oops-question-in-python](https://github.com/sakshimanapure148/oops-question-in-python)

---

*Practising Python OOP by building useful, menu-based applications.*
