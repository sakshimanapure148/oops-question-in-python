"""
Monthly Savings Goal Tracker
Manage savings targets, deposits, deadlines and progress with Python OOP.
"""

import csv
import json
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path("savings_goals.json")
REPORT_FILE = Path("savings_report.csv")
HISTORY_FILE = Path("savings_deposit_history.csv")


class SavingsGoal:
    def __init__(self, name, target_amount, saved_amount=0, deadline="Not set",
                 created_on=None, deposits=None):
        self.name = name
        self.target_amount = target_amount
        self.saved_amount = saved_amount
        self.deadline = deadline
        self.created_on = created_on or date.today().isoformat()
        self.deposits = deposits or []

    @property
    def remaining_amount(self):
        return max(0, self.target_amount - self.saved_amount)

    @property
    def progress(self):
        if self.target_amount <= 0:
            return 0
        return min(100, (self.saved_amount / self.target_amount) * 100)

    @property
    def is_completed(self):
        return self.saved_amount >= self.target_amount

    def add_saving(self, amount, note="Regular deposit"):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self.saved_amount += amount
        self.deposits.append({
            "amount": amount,
            "date": date.today().isoformat(),
            "note": note.strip() or "Regular deposit",
        })

    def update_target(self, new_target):
        if new_target <= 0:
            raise ValueError("Target amount must be greater than zero.")
        self.target_amount = new_target

    def to_dict(self):
        return {
            "name": self.name,
            "target_amount": self.target_amount,
            "saved_amount": self.saved_amount,
            "deadline": self.deadline,
            "created_on": self.created_on,
            "deposits": self.deposits,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["name"],
            data["target_amount"],
            data.get("saved_amount", 0),
            data.get("deadline", "Not set"),
            data.get("created_on"),
            data.get("deposits", []),
        )


class SavingsTracker:
    def __init__(self):
        self.goals = []
        self.load_data()

    def load_data(self):
        if not DATA_FILE.exists():
            return
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                records = json.load(file)
            if not isinstance(records, list):
                raise ValueError("Saved data must contain a list.")
            self.goals = [SavingsGoal.from_dict(item) for item in records]
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print(f"Saved data could not be loaded: {error}")
            print("Starting with an empty tracker.")

    def save_data(self):
        temporary_file = DATA_FILE.with_suffix(".tmp")
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump([goal.to_dict() for goal in self.goals], file, indent=4)
        temporary_file.replace(DATA_FILE)

    def add_goal(self, name, target, deadline):
        name = name.strip()
        if not name:
            raise ValueError("Goal name cannot be empty.")
        if self.find_goal(name):
            raise ValueError("A goal with this name already exists.")
        if target <= 0:
            raise ValueError("Target amount must be greater than zero.")
        self.goals.append(SavingsGoal(name, target, deadline=deadline))
        self.save_data()

    def find_goal(self, name):
        return next(
            (goal for goal in self.goals if goal.name.casefold() == name.strip().casefold()),
            None
        )

    def search_goals(self, keyword):
        keyword = keyword.casefold().strip()
        return [goal for goal in self.goals if keyword in goal.name.casefold()]

    def deposit(self, name, amount, note="Regular deposit"):
        goal = self.find_goal(name)
        if goal is None:
            raise ValueError("Goal not found.")
        goal.add_saving(amount, note)
        self.save_data()
        return goal

    def update_goal(self, name, new_target=None, new_deadline=None):
        goal = self.find_goal(name)
        if goal is None:
            raise ValueError("Goal not found.")
        if new_target is not None:
            goal.update_target(new_target)
        if new_deadline is not None:
            goal.deadline = new_deadline or "Not set"
        self.save_data()
        return goal

    def delete_goal(self, name):
        goal = self.find_goal(name)
        if goal is None:
            raise ValueError("Goal not found.")
        self.goals.remove(goal)
        self.save_data()

    def show_goals(self, selected_goals=None):
        selected_goals = self.goals if selected_goals is None else selected_goals
        if not selected_goals:
            print("\nNo matching savings goals found.")
            return
        print("\n" + "=" * 78)
        print(f"{'GOAL':20} {'SAVED':>11} {'TARGET':>11} {'LEFT':>11} {'PROGRESS':>11}")
        print("-" * 78)
        for goal in selected_goals:
            status = "Completed" if goal.is_completed else "In progress"
            print(
                f"{goal.name[:20]:20} "
                f"₹{goal.saved_amount:>10.2f} "
                f"₹{goal.target_amount:>10.2f} "
                f"₹{goal.remaining_amount:>10.2f} "
                f"{goal.progress:>9.1f}%"
            )
            print(f"  Deadline: {goal.deadline} | Status: {status}")
        print("=" * 78)

    def show_summary(self):
        total_target = sum(goal.target_amount for goal in self.goals)
        total_saved = sum(goal.saved_amount for goal in self.goals)
        completed = sum(goal.is_completed for goal in self.goals)
        total_deposits = sum(len(goal.deposits) for goal in self.goals)
        overall_progress = (total_saved / total_target * 100) if total_target else 0
        print("\n========== SAVINGS SUMMARY ==========")
        print(f"Number of goals       : {len(self.goals)}")
        print(f"Total target          : ₹{total_target:.2f}")
        print(f"Total saved           : ₹{total_saved:.2f}")
        print(f"Amount remaining      : ₹{max(0, total_target - total_saved):.2f}")
        print(f"Overall progress      : {min(100, overall_progress):.1f}%")
        print(f"Completed goals       : {completed}")
        print(f"Total deposit entries : {total_deposits}")
        print("=====================================")

    def show_deposit_history(self, name):
        goal = self.find_goal(name)
        if goal is None:
            raise ValueError("Goal not found.")
        if not goal.deposits:
            print("No deposit history available for this goal.")
            return
        print(f"\nDeposit history: {goal.name}")
        print("-" * 60)
        for entry in goal.deposits:
            print(
                f"{entry.get('date', 'Unknown date')} | "
                f"₹{entry.get('amount', 0):.2f} | "
                f"{entry.get('note', 'Regular deposit')}"
            )

    def export_csv(self):
        fields = [
            "name", "target_amount", "saved_amount", "remaining_amount",
            "progress_percent", "deadline", "created_on", "status"
        ]
        with REPORT_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            for goal in self.goals:
                writer.writerow({
                    "name": goal.name,
                    "target_amount": goal.target_amount,
                    "saved_amount": goal.saved_amount,
                    "remaining_amount": goal.remaining_amount,
                    "progress_percent": round(goal.progress, 2),
                    "deadline": goal.deadline,
                    "created_on": goal.created_on,
                    "status": "Completed" if goal.is_completed else "In progress",
                })
        print(f"Goal report exported to {REPORT_FILE}")

    def export_deposit_history(self):
        with HISTORY_FILE.open("w", newline="", encoding="utf-8") as file:
            fields = ["goal_name", "deposit_date", "amount", "note"]
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            for goal in self.goals:
                for entry in goal.deposits:
                    writer.writerow({
                        "goal_name": goal.name,
                        "deposit_date": entry.get("date", ""),
                        "amount": entry.get("amount", 0),
                        "note": entry.get("note", ""),
                    })
        print(f"Deposit history exported to {HISTORY_FILE}")


def read_amount(message):
    try:
        amount = float(input(message))
        if not amount > 0:
            raise ValueError
        return round(amount, 2)
    except ValueError:
        print("Please enter a valid amount greater than zero.")
        return None


def read_deadline():
    value = input("Enter deadline (YYYY-MM-DD) or press Enter to skip: ").strip()
    if not value:
        return "Not set"
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return value
    except ValueError:
        print("Invalid date format. Deadline was left as Not set.")
        return "Not set"


def main():
    tracker = SavingsTracker()
    while True:
        print("\n========== MONTHLY SAVINGS GOAL TRACKER ==========")
        print("1. Add a savings goal")
        print("2. Record a deposit")
        print("3. View all goals")
        print("4. View savings summary")
        print("5. Update a goal")
        print("6. Search goals")
        print("7. View deposit history")
        print("8. Delete a goal")
        print("9. Export goal report to CSV")
        print("10. Export deposit history to CSV")
        print("11. Exit")

        choice = input("Choose an option (1-11): ").strip()

        if choice == "1":
            name = input("Enter goal name: ").strip()
            target = read_amount("Enter target amount (₹): ")
            if target is None:
                continue
            deadline = read_deadline()
            try:
                tracker.add_goal(name, target, deadline)
                print("Savings goal added successfully.")
            except ValueError as error:
                print(error)

        elif choice == "2":
            name = input("Enter goal name: ").strip()
            amount = read_amount("Enter deposit amount (₹): ")
            if amount is None:
                continue
            note = input("Add a short deposit note (optional): ")
            try:
                goal = tracker.deposit(name, amount, note)
                print(f"Deposit recorded. Progress: {goal.progress:.1f}%")
                if goal.is_completed:
                    print("Congratulations! This savings target is complete.")
            except ValueError as error:
                print(error)

        elif choice == "3":
            tracker.show_goals()

        elif choice == "4":
            tracker.show_summary()

        elif choice == "5":
            name = input("Enter goal name to update: ").strip()
            goal = tracker.find_goal(name)
            if goal is None:
                print("Goal not found.")
                continue
            print("1. Update target amount")
            print("2. Update deadline")
            print("3. Update both")
            update_choice = input("Choose update option: ").strip()
            new_target = None
            new_deadline = None
            if update_choice in ("1", "3"):
                new_target = read_amount("Enter new target amount (₹): ")
                if new_target is None:
                    continue
            if update_choice in ("2", "3"):
                new_deadline = read_deadline()
            if update_choice not in ("1", "2", "3"):
                print("Invalid update option.")
                continue
            try:
                tracker.update_goal(name, new_target, new_deadline)
                print("Goal updated successfully.")
            except ValueError as error:
                print(error)

        elif choice == "6":
            keyword = input("Enter goal name or part of its name: ")
            tracker.show_goals(tracker.search_goals(keyword))

        elif choice == "7":
            name = input("Enter goal name: ").strip()
            try:
                tracker.show_deposit_history(name)
            except ValueError as error:
                print(error)

        elif choice == "8":
            name = input("Enter goal name to delete: ").strip()
            try:
                tracker.delete_goal(name)
                print("Goal deleted successfully.")
            except ValueError as error:
                print(error)

        elif choice == "9":
            tracker.export_csv()

        elif choice == "10":
            tracker.export_deposit_history()

        elif choice == "11":
            tracker.save_data()
            print("Your savings data is saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please select from 1 to 11.")


if __name__ == "__main__":
    main()
