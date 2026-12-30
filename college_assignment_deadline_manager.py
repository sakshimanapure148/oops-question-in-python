from datetime import date, datetime
import json
from pathlib import Path


DATA_FILE = Path("assignments.json")
DATE_FORMAT = "%Y-%m-%d"


class Assignment:
    def __init__(self, title, subject, due_date, priority="Medium", status="Pending"):
        self.title = title
        self.subject = subject
        self.due_date = due_date
        self.priority = priority
        self.status = status

    def days_left(self):
        due = datetime.strptime(self.due_date, DATE_FORMAT).date()
        return (due - date.today()).days

    def to_dict(self):
        return {
            "title": self.title,
            "subject": self.subject,
            "due_date": self.due_date,
            "priority": self.priority,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["title"],
            data["subject"],
            data["due_date"],
            data.get("priority", "Medium"),
            data.get("status", "Pending"),
        )


class AssignmentManager:
    VALID_PRIORITIES = ("Low", "Medium", "High")
    VALID_STATUSES = ("Pending", "In Progress", "Completed")

    def __init__(self):
        self.assignments = []
        self.load_assignments()

    def add_assignment(self):
        title = input("Assignment title: ").strip()
        subject = input("Subject name: ").strip()
        due_date = input("Due date (YYYY-MM-DD): ").strip()
        priority = input("Priority (Low/Medium/High) [Medium]: ").strip().title() or "Medium"

        if not title or not subject:
            print("Title and subject cannot be empty.")
            return

        try:
            datetime.strptime(due_date, DATE_FORMAT)
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
            return

        if priority not in self.VALID_PRIORITIES:
            print("Choose Low, Medium, or High priority.")
            return

        self.assignments.append(Assignment(title, subject, due_date, priority))
        self.save_assignments()
        print("Assignment added successfully.")

    def show_assignments(self, status_filter=None):
        selected = self.assignments
        if status_filter:
            selected = [item for item in selected if item.status == status_filter]

        if not selected:
            print("No assignments found.")
            return

        print("\n" + "-" * 76)
        print(f"{'No.':<5}{'Assignment':<23}{'Subject':<15}{'Due date':<13}{'Priority':<10}{'Status'}")
        print("-" * 76)

        for number, item in enumerate(sorted(selected, key=lambda x: x.due_date), start=1):
            print(
                f"{number:<5}{item.title[:21]:<23}{item.subject[:13]:<15}"
                f"{item.due_date:<13}{item.priority:<10}{item.status}"
            )
            remaining = item.days_left()
            if item.status != "Completed":
                if remaining < 0:
                    print(f"     Overdue by {abs(remaining)} day(s)")
                elif remaining == 0:
                    print("     Due today!")
                else:
                    print(f"     {remaining} day(s) remaining")
        print("-" * 76)

    def update_status(self):
        self.show_assignments()
        if not self.assignments:
            return

        try:
            number = int(input("Enter assignment number to update: "))
            if number < 1 or number > len(self.assignments):
                raise ValueError
        except ValueError:
            print("Enter a valid assignment number.")
            return

        ordered = sorted(self.assignments, key=lambda x: x.due_date)
        assignment = ordered[number - 1]
        new_status = input("New status (Pending/In Progress/Completed): ").strip().title()

        if new_status not in self.VALID_STATUSES:
            print("Invalid status.")
            return

        assignment.status = new_status
        self.save_assignments()
        print("Assignment status updated.")

    def delete_assignment(self):
        self.show_assignments()
        if not self.assignments:
            return

        try:
            number = int(input("Enter assignment number to delete: "))
            ordered = sorted(self.assignments, key=lambda x: x.due_date)
            if number < 1 or number > len(ordered):
                raise ValueError
        except ValueError:
            print("Enter a valid assignment number.")
            return

        removed = ordered[number - 1]
        self.assignments.remove(removed)
        self.save_assignments()
        print(f"Deleted: {removed.title}")

    def show_summary(self):
        total = len(self.assignments)
        completed = sum(item.status == "Completed" for item in self.assignments)
        pending = sum(item.status == "Pending" for item in self.assignments)
        in_progress = sum(item.status == "In Progress" for item in self.assignments)
        overdue = sum(
            item.status != "Completed" and item.days_left() < 0
            for item in self.assignments
        )

        print("\n========== ASSIGNMENT SUMMARY ==========")
        print(f"Total assignments : {total}")
        print(f"Pending           : {pending}")
        print(f"In progress       : {in_progress}")
        print(f"Completed         : {completed}")
        print(f"Overdue           : {overdue}")
        if total:
            print(f"Completion rate   : {completed / total * 100:.1f}%")
        print("========================================")

    def save_assignments(self):
        try:
            with DATA_FILE.open("w", encoding="utf-8") as file:
                json.dump(
                    [item.to_dict() for item in self.assignments],
                    file,
                    indent=4,
                )
        except OSError as error:
            print(f"Could not save assignments: {error}")

    def load_assignments(self):
        if not DATA_FILE.exists():
            return

        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                records = json.load(file)

            if not isinstance(records, list):
                raise ValueError("Saved data must be a list.")

            self.assignments = [Assignment.from_dict(record) for record in records]
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print(f"Could not load saved assignments: {error}")
            self.assignments = []

    def run(self):
        while True:
            print("\n===== COLLEGE ASSIGNMENT DEADLINE MANAGER =====")
            print("1. Add assignment")
            print("2. View all assignments")
            print("3. View pending assignments")
            print("4. Update assignment status")
            print("5. Delete assignment")
            print("6. View summary")
            print("7. Exit")

            choice = input("Choose an option (1-7): ").strip()

            if choice == "1":
                self.add_assignment()
            elif choice == "2":
                self.show_assignments()
            elif choice == "3":
                self.show_assignments("Pending")
            elif choice == "4":
                self.update_status()
            elif choice == "5":
                self.delete_assignment()
            elif choice == "6":
                self.show_summary()
            elif choice == "7":
                print("Your assignment list is saved. Keep up the good work!")
                break
            else:
                print("Invalid choice. Please select from 1 to 7.")


if __name__ == "__main__":
    manager = AssignmentManager()
    manager.run()
