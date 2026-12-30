from datetime import date, datetime
import json
from pathlib import Path


DATA_FILE = Path("assignments.json")
DATE_FORMAT = "%Y-%m-%d"


class Assignment:
    """Store the details of one college assignment."""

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
    """Manage assignments and save them in a JSON file."""

    VALID_PRIORITIES = ("Low", "Medium", "High")
    VALID_STATUSES = ("Pending", "In Progress", "Completed")

    def __init__(self):
        self.assignments = []
        self.load_assignments()

    @staticmethod
    def get_valid_date(prompt):
        """Ask until a valid YYYY-MM-DD date is entered."""
        while True:
            entered_date = input(prompt).strip()
            try:
                datetime.strptime(entered_date, DATE_FORMAT)
                return entered_date
            except ValueError:
                print("Invalid date. Please use YYYY-MM-DD (example: 2026-12-31).")

    @staticmethod
    def get_sorted_assignments(assignments):
        return sorted(assignments, key=lambda item: item.due_date)

    def choose_assignment(self, action):
        """Return an assignment selected from the displayed, sorted list."""
        ordered = self.get_sorted_assignments(self.assignments)
        if not ordered:
            print("No assignments available.")
            return None

        self.show_assignments()
        try:
            number = int(input(f"Enter assignment number to {action}: "))
            if not 1 <= number <= len(ordered):
                raise ValueError
            return ordered[number - 1]
        except ValueError:
            print("Please enter a valid assignment number.")
            return None

    def add_assignment(self):
        title = input("Assignment title: ").strip()
        subject = input("Subject name: ").strip()

        if not title or not subject:
            print("Title and subject cannot be empty.")
            return

        due_date = self.get_valid_date("Due date (YYYY-MM-DD): ")
        priority = input("Priority (Low/Medium/High) [Medium]: ").strip().title() or "Medium"

        if priority not in self.VALID_PRIORITIES:
            print("Choose Low, Medium, or High priority.")
            return

        self.assignments.append(Assignment(title, subject, due_date, priority))
        self.save_assignments()
        print("Assignment added successfully.")

    def show_assignments(self, status_filter=None, search_text=None):
        selected = self.assignments

        if status_filter:
            selected = [item for item in selected if item.status == status_filter]

        if search_text:
            search_text = search_text.casefold()
            selected = [
                item for item in selected
                if search_text in item.title.casefold()
                or search_text in item.subject.casefold()
            ]

        ordered = self.get_sorted_assignments(selected)
        if not ordered:
            print("No matching assignments found.")
            return

        print("\n" + "-" * 88)
        print(
            f"{'No.':<5}{'Assignment':<23}{'Subject':<16}"
            f"{'Due date':<13}{'Priority':<10}{'Status'}"
        )
        print("-" * 88)

        for number, item in enumerate(ordered, start=1):
            print(
                f"{number:<5}{item.title[:21]:<23}{item.subject[:14]:<16}"
                f"{item.due_date:<13}{item.priority:<10}{item.status}"
            )

            if item.status != "Completed":
                remaining = item.days_left()
                if remaining < 0:
                    print(f"     Overdue by {abs(remaining)} day(s)")
                elif remaining == 0:
                    print("     Due today!")
                else:
                    print(f"     {remaining} day(s) remaining")

        print("-" * 88)

    def edit_assignment(self):
        assignment = self.choose_assignment("edit")
        if assignment is None:
            return

        print("Press Enter to keep the current value.")
        title = input(f"Title [{assignment.title}]: ").strip()
        subject = input(f"Subject [{assignment.subject}]: ").strip()
        due_date = input(f"Due date [{assignment.due_date}]: ").strip()
        priority = input(f"Priority [{assignment.priority}]: ").strip().title()

        if due_date:
            try:
                datetime.strptime(due_date, DATE_FORMAT)
            except ValueError:
                print("Invalid date. Changes were not saved.")
                return

        if priority and priority not in self.VALID_PRIORITIES:
            print("Invalid priority. Choose Low, Medium, or High.")
            return

        assignment.title = title or assignment.title
        assignment.subject = subject or assignment.subject
        assignment.due_date = due_date or assignment.due_date
        assignment.priority = priority or assignment.priority

        self.save_assignments()
        print("Assignment details updated successfully.")

    def update_status(self):
        assignment = self.choose_assignment("update")
        if assignment is None:
            return

        print("Available statuses:", ", ".join(self.VALID_STATUSES))
        new_status = input("New status: ").strip().title()

        if new_status not in self.VALID_STATUSES:
            print("Invalid status.")
            return

        assignment.status = new_status
        self.save_assignments()
        print("Assignment status updated.")

    def delete_assignment(self):
        assignment = self.choose_assignment("delete")
        if assignment is None:
            return

        confirm = input(f"Delete '{assignment.title}'? (y/n): ").strip().lower()
        if confirm == "y":
            self.assignments.remove(assignment)
            self.save_assignments()
            print("Assignment deleted.")
        else:
            print("Delete cancelled.")

    def search_assignments(self):
        search_text = input("Search by assignment title or subject: ").strip()
        if not search_text:
            print("Please enter a word to search.")
            return
        self.show_assignments(search_text=search_text)

    def show_upcoming_assignments(self):
        today = date.today()
        upcoming = [
            item for item in self.assignments
            if item.status != "Completed"
            and 0 <= item.days_left() <= 7
        ]

        if not upcoming:
            print("No upcoming deadlines in the next 7 days.")
            return

        print("\nAssignments due within the next 7 days:")
        self.show_selected_assignments(upcoming)

    def show_selected_assignments(self, assignments):
        ordered = self.get_sorted_assignments(assignments)
        print("\n" + "-" * 76)
        for number, item in enumerate(ordered, start=1):
            print(
                f"{number}. {item.title} | {item.subject} | "
                f"{item.due_date} | {item.priority} | {item.status}"
            )
        print("-" * 76)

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
                    ensure_ascii=False,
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

            loaded_assignments = []
            for record in records:
                if not isinstance(record, dict):
                    raise ValueError("An assignment record is not valid.")
                assignment = Assignment.from_dict(record)

                # Check saved values before adding them to the list.
                datetime.strptime(assignment.due_date, DATE_FORMAT)
                if not assignment.title or not assignment.subject:
                    raise ValueError("An assignment has an empty title or subject.")
                if assignment.priority not in self.VALID_PRIORITIES:
                    raise ValueError("An assignment has an invalid priority.")
                if assignment.status not in self.VALID_STATUSES:
                    raise ValueError("An assignment has an invalid status.")

                loaded_assignments.append(assignment)

            self.assignments = loaded_assignments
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
            print("7. Edit assignment details")
            print("8. Search assignments")
            print("9. View deadlines in the next 7 days")
            print("10. Exit")

            choice = input("Choose an option (1-10): ").strip()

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
                self.edit_assignment()
            elif choice == "8":
                self.search_assignments()
            elif choice == "9":
                self.show_upcoming_assignments()
            elif choice == "10":
                print("Your assignment list is saved. Keep up the good work!")
                break
            else:
                print("Invalid choice. Please select from 1 to 10.")


if __name__ == "__main__":
    manager = AssignmentManager()
    manager.run()
