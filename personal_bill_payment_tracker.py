"""
Personal Bill Payment Tracker
Manage bills, due dates and payment records using Python OOP.
"""
import csv
import json
from datetime import date, datetime, timedelta
from pathlib import Path

DATA_FILE = Path("bill_records.json")
REPORT_FILE = Path("bill_payment_report.csv")


class Bill:
    def __init__(self, bill_id, title, category, amount, due_date,
                 status="Pending", paid_on="Not paid", note="", payment_method="Not recorded"):
        self.bill_id = bill_id
        self.title = title
        self.category = category
        self.amount = amount
        self.due_date = due_date
        self.status = status
        self.paid_on = paid_on
        self.note = note

    @property
    def is_overdue(self):
        if self.status == "Paid":
            return False
        try:
            due = datetime.strptime(self.due_date, "%Y-%m-%d").date()
            return due < date.today()
        except ValueError:
            return False

    def mark_paid(self):
        self.status = "Paid"
        self.paid_on = date.today().isoformat()

    def to_dict(self):
        return {
            "bill_id": self.bill_id, "title": self.title,
            "category": self.category, "amount": self.amount,
            "due_date": self.due_date, "status": self.status,
            "paid_on": self.paid_on, "note": self.note,\n            "payment_method": self.payment_method,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["bill_id"], data["title"], data["category"],
            data["amount"], data["due_date"],
            data.get("status", "Pending"), data.get("paid_on", "Not paid"),
            data.get("note", ""),
        )


class BillTracker:
    def __init__(self):
        self.bills = []
        self.load_data()

    def load_data(self):
        if not DATA_FILE.exists():
            return
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                records = json.load(file)
            if not isinstance(records, list):
                raise ValueError("Bill data must be a list.")
            self.bills = [Bill.from_dict(item) for item in records]
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print(f"Could not load saved bills: {error}")
            print("Starting with an empty bill list.")

    def save_data(self):
        temp_file = DATA_FILE.with_suffix(".tmp")
        with temp_file.open("w", encoding="utf-8") as file:
            json.dump([bill.to_dict() for bill in self.bills], file, indent=4)
        temp_file.replace(DATA_FILE)

    def next_id(self):
        return max((bill.bill_id for bill in self.bills), default=0) + 1

    def find_bill(self, bill_id):
        return next((bill for bill in self.bills if bill.bill_id == bill_id), None)

    def add_bill(self, title, category, amount, due_date, note=""):
        title, category = title.strip(), category.strip()
        if not title or not category:
            raise ValueError("Bill title and category cannot be empty.")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must use YYYY-MM-DD format.")
        bill = Bill(self.next_id(), title, category, amount, due_date, note=note.strip())
        self.bills.append(bill)
        self.save_data()
        return bill

    def mark_bill_paid(self, bill_id, payment_method="Not recorded"):
        bill = self.find_bill(bill_id)
        if bill is None:
            raise ValueError("Bill ID not found.")
        if bill.status == "Paid":
            raise ValueError("This bill is already marked as paid.")
        bill.mark_paid()
        self.save_data()
        return bill

    def update_bill(self, bill_id, title=None, category=None, amount=None,
                    due_date=None, note=None):
        bill = self.find_bill(bill_id)
        if bill is None:
            raise ValueError("Bill ID not found.")
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty.")
            bill.title = title.strip()
        if category is not None:
            if not category.strip():
                raise ValueError("Category cannot be empty.")
            bill.category = category.strip()
        if amount is not None:
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")
            bill.amount = amount
        if due_date is not None:
            try:
                datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                raise ValueError("Date must use YYYY-MM-DD format.")
            bill.due_date = due_date
        if note is not None:
            bill.note = note.strip()
        self.save_data()
        return bill

    def delete_bill(self, bill_id):
        bill = self.find_bill(bill_id)
        if bill is None:
            raise ValueError("Bill ID not found.")
        self.bills.remove(bill)
        self.save_data()

    def search_bills(self, keyword):
        keyword = keyword.casefold().strip()
        return [bill for bill in self.bills
                if keyword in bill.title.casefold()
                or keyword in bill.category.casefold()]

    def pending_bills(self):
        return [bill for bill in self.bills if bill.status == "Pending"]

    def paid_bills(self):
        return [bill for bill in self.bills if bill.status == "Paid"]

    def overdue_bills(self):
        return [bill for bill in self.bills if bill.is_overdue]

    def upcoming_bills(self, days=7):
        today = date.today()
        last_day = today + timedelta(days=days)
        result = []
        for bill in self.pending_bills():
            due = datetime.strptime(bill.due_date, "%Y-%m-%d").date()
            if today <= due <= last_day:
                result.append(bill)
        return sorted(result, key=lambda bill: bill.due_date)

    def category_summary(self):
        totals = {}
        for bill in self.bills:
            totals.setdefault(bill.category, {"total": 0, "paid": 0, "pending": 0})
            totals[bill.category]["total"] += bill.amount
            if bill.status == "Paid":
                totals[bill.category]["paid"] += bill.amount
            else:
                totals[bill.category]["pending"] += bill.amount
        if not totals:
            print("\\nNo category records available.")
            return
        print("\\n========== CATEGORY-WISE SUMMARY ==========")
        for category, values in sorted(totals.items()):
            print(f"{category}: Total ₹{values['total']:.2f} | "
                  f"Paid ₹{values['paid']:.2f} | Pending ₹{values['pending']:.2f}")

    def show_sorted_bills(self):
        self.show_bills(sorted(self.bills, key=lambda bill: bill.due_date))

    def show_bills(self, bills=None):
        bills = self.bills if bills is None else bills
        if not bills:
            print("\nNo bills found.")
            return
        print("\n" + "-" * 91)
        print(f"{'ID':<5}{'BILL':<23}{'CATEGORY':<16}{'AMOUNT':>12}  {'DUE DATE':<13}{'STATUS'}")
        print("-" * 91)
        for bill in bills:
            status = "Overdue" if bill.is_overdue else bill.status
            print(f"{bill.bill_id:<5}{bill.title[:22]:<23}{bill.category[:15]:<16}"
                  f"₹{bill.amount:>10.2f}  {bill.due_date:<13}{status}")
        print("-" * 91)

    def show_summary(self):
        total = sum(b.amount for b in self.bills)
        paid = sum(b.amount for b in self.paid_bills())
        pending = sum(b.amount for b in self.pending_bills())
        overdue = sum(b.amount for b in self.overdue_bills())
        print("\n========== BILL SUMMARY ==========")
        print(f"Total bills          : {len(self.bills)}")
        print(f"Total bill amount    : ₹{total:.2f}")
        print(f"Paid amount          : ₹{paid:.2f}")
        print(f"Pending amount       : ₹{pending:.2f}")
        print(f"Overdue amount       : ₹{overdue:.2f}")
        print(f"Paid bills           : {len(self.paid_bills())}")
        print(f"Pending bills        : {len(self.pending_bills())}")
        print(f"Overdue bills        : {len(self.overdue_bills())}")
        print("==================================")

    def export_csv(self):
        fields = ["bill_id", "title", "category", "amount", "due_date",
                  "status", "paid_on", "payment_method", "note", "overdue"]
        with REPORT_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            for bill in self.bills:
                record = bill.to_dict()
                record["overdue"] = "Yes" if bill.is_overdue else "No"
                writer.writerow(record)
        print(f"Report saved to {REPORT_FILE}")


def read_amount(message):
    try:
        amount = float(input(message))
        if amount <= 0:
            raise ValueError
        return round(amount, 2)
    except ValueError:
        print("Enter a valid amount greater than zero.")
        return None


def read_date(message):
    value = input(message).strip()
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return value
    except ValueError:
        print("Enter date in YYYY-MM-DD format.")
        return None


def read_bill_id():
    try:
        bill_id = int(input("Enter bill ID: "))
        if bill_id <= 0:
            raise ValueError
        return bill_id
    except ValueError:
        print("Enter a valid positive bill ID.")
        return None


def main():
    tracker = BillTracker()
    while True:
        print("\n========== PERSONAL BILL PAYMENT TRACKER ==========")
        print("1. Add a bill")
        print("2. View all bills")
        print("3. Mark a bill as paid")
        print("4. Update a bill")
        print("5. Delete a bill")
        print("6. Search bills")
        print("7. View pending bills")
        print("8. View paid bills")
        print("9. View overdue bills")
        print("10. View payment summary")
        print("11. Export report to CSV")
        print("12. Exit")\n        print("13. View bills due in next 7 days")\n        print("14. View category-wise summary")\n        print("15. View bills sorted by due date")
        choice = input("Choose an option (1-15): ").strip()

        if choice == "1":
            title = input("Bill title: ").strip()
            category = input("Category (Electricity/Rent/Internet etc.): ").strip()
            amount = read_amount("Amount (₹): ")
            if amount is None:
                continue
            due_date = read_date("Due date (YYYY-MM-DD): ")
            if due_date is None:
                continue
            note = input("Note (optional): ")
            try:
                bill = tracker.add_bill(title, category, amount, due_date, note)
                print(f"Bill added successfully. Bill ID: {bill.bill_id}")
            except ValueError as error:
                print(error)

        elif choice == "2":
            tracker.show_bills()

        elif choice == "3":
            bill_id = read_bill_id()
            if bill_id is not None:
                try:
                    method = input("Payment method (Cash/UPI/Card/Bank): ").strip() or "Not recorded"\n                    print(f"{tracker.mark_bill_paid(bill_id, method).title} marked as paid.")
                except ValueError as error:
                    print(error)

        elif choice == "4":
            bill_id = read_bill_id()
            if bill_id is None:
                continue
            bill = tracker.find_bill(bill_id)
            if bill is None:
                print("Bill ID not found.")
                continue
            print("Press Enter to keep the current value.")
            title = input(f"Title [{bill.title}]: ").strip()
            category = input(f"Category [{bill.category}]: ").strip()
            amount_text = input(f"Amount [{bill.amount}]: ").strip()
            date_text = input(f"Due date [{bill.due_date}]: ").strip()
            note_text = input(f"Note [{bill.note}]: ").strip()
            try:
                amount = float(amount_text) if amount_text else None
                tracker.update_bill(bill_id, title or None, category or None,
                                    amount, date_text or None,
                                    note_text if note_text else None)
                print("Bill updated successfully.")
            except ValueError as error:
                print(f"Update failed: {error}")

        elif choice == "5":
            bill_id = read_bill_id()
            if bill_id is not None:
                try:
                    tracker.delete_bill(bill_id)
                    print("Bill deleted successfully.")
                except ValueError as error:
                    print(error)

        elif choice == "6":
            keyword = input("Search by bill title or category: ")
            tracker.show_bills(tracker.search_bills(keyword))
        elif choice == "7":
            tracker.show_bills(tracker.pending_bills())
        elif choice == "8":
            tracker.show_bills(tracker.paid_bills())
        elif choice == "9":
            tracker.show_bills(tracker.overdue_bills())
        elif choice == "10":
            tracker.show_summary()
        elif choice == "11":
            tracker.export_csv()
        elif choice == "12":
            tracker.save_data()
            print("Bill records saved. Goodbye!")
            break
        else:
            print("Invalid choice. Select a number from 1 to 15.")


if __name__ == "__main__":
    main()
