# Personal Bill Payment Tracker

A menu-based Python project to manage personal bills, due dates and payment records. It is built with classes and simple Python concepts.

## Features

- Add bills with title, category, amount and due date.
- View all saved bills.
- Mark a pending bill as paid.
- Update bill details and delete a bill.
- Search by bill title or category.
- View pending, paid and overdue bills separately.
- View total, paid, pending and overdue amounts.
- Export bill details to a CSV report.\n- Record the payment method (Cash, UPI, Card or Bank).\n- View bills due within the next seven days.\n- View category-wise paid and pending totals.\n- Sort bills by due date.
- Save records in JSON and load them when the program starts.
- Validate amounts, dates and bill IDs.

## Run the Project

```bash
py personal_bill_payment_tracker.py
```

You can also use `python personal_bill_payment_tracker.py`.

## Menu

1. Add a bill
2. View all bills
3. Mark a bill as paid
4. Update a bill
5. Delete a bill
6. Search bills
7. View pending bills
8. View paid bills
9. View overdue bills
10. View payment summary
11. Export report to CSV
12. Exit\n13. View bills due in next 7 days\n14. View category-wise summary\n15. View bills sorted by due date

## Files Created

| File | Purpose |
|---|---|
| `bill_records.json` | Saves bill records between runs. |
| `bill_payment_report.csv` | Stores the exported bill report, including payment method. |

## Python Concepts Used

- Classes, objects and constructors
- Instance methods and properties
- Class method (`from_dict`)
- Lists and dictionaries
- Loops and conditions
- Date handling with `datetime`
- JSON and CSV file handling
- Input validation and exception handling

## Example Bill

| Field | Example |
|---|---|
| Bill title | Internet Bill |
| Category | Internet |
| Amount | ₹799 |
| Due date | 2027-01-10 |
| Status | Pending |

The overdue status is calculated from the due date. A bill marked as paid will not appear in the overdue list.

## Author

**Sakshi Manapure**  
BCA Student | Python Full Stack Learner

GitHub: [sakshimanapure148](https://github.com/sakshimanapure148)
