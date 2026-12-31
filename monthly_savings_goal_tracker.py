"""
Monthly Savings Goal Tracker
Practise Python OOP by creating savings goals and recording deposits.
"""

import csv
import json
from datetime import date
from pathlib import Path

DATA_FILE = Path("savings_goals.json")
REPORT_FILE = Path("savings_report.csv")


class SavingsGoal:
    def __init__(self, name, target_amount, saved_amount=0, deadline="Not set"):
        self.name = name
        self.target_amount = target_amount
        self.saved_amount = saved_amount
        self.deadline = deadline

    @property
    def remaining_amount(self):
        return max(0, self.target_amount - self.saved_amount)

    @property
    def progress(self):
        if self.target_amount == 0:
            return 0
        return min(100, (self.saved_amount / self.target_amount) * 100)

    def add_saving(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self.saved_amount += amount

    def to_dict(self):
        return {
            "name": self.name,
            "target_amount": self.target_amount,
            "saved_amount": self.saved_amount,
            "deadline": self.deadline,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["name"],
            data["target_amount"],
            data.get("saved_amount", 0),
            data.get("deadline", "Not set"),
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
            self.goals = [SavingsGoal.from_dict(item) for item in records]
        except (json.JSONDecodeError, KeyError, TypeError):
            print("Saved data could not be read. Starting with an empty tracker.")

    def save_data(self):
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump([goal.to_dict() for goal in self.goals], file, indent=4)

    def add_goal(self, name, target, deadline):
        if any(goal.name.lower() == name.lower() for goal in self.goals):
            raise ValueError("A goal with this name already exists.")
        if target <= 0:
            raise ValueError("Target amount must be greater than zero.")
        self.goals.append(SavingsGoal(name, target, deadline=deadline))
        self.save_data()

    def find_goal(self, name):
        for goal in self.goals:
            if goal.name.lower() == name.lower():
                return goal
        return None

    def deposit(self, name, amount):
        goal = self.find_goal(name)
        if goal is None:
            raise ValueError("Goal not found.")
        goal.add_saving(amount)
        self.save_data()
        return goal

    def delete_goal(self, name):
        goal = self.find_goal(name)
        if goal is None:
            raise ValueError("Goal not found.")
        self.goals.remove(goal)
        self.save_data()

    def show_goals(self):
        if not self.goals:
            print("\nNo savings goals added yet.")
            return
        print("\n" + "=" * 68)
        print(f"{'GOAL':20} {'SAVED':>10} {'TARGET':>10} {'LEFT':>10} {'PROGRESS':>10}")
        print("-" * 68)
        for goal in self.goals:
            print(
                f"{goal.name[:20]:20} "
                f"₹{goal.saved_amount:>9.2f} "
                f"₹{goal.target_amount:>9.2f} "
                f"₹{goal.remaining_amount:>9.2f} "
                f"{goal.progress:>8.1f}%"
            )
            print(f"  Deadline: {goal.deadline}")
        print("=" * 68)

    def show_summary(self):
        total_target = sum(goal.target_amount for goal in self.goals)
        total_saved = sum(goal.saved_amount for goal in self.goals)
        completed = sum(goal.remaining_amount == 0 for goal in self.goals)
        print("\nSAVINGS SUMMARY")
        print(f"Number of goals : {len(self.goals)}")
        print(f"Total target    : ₹{total_target:.2f}")
        print(f"Total saved     : ₹{total_saved:.2f}")
        print(f"Amount remaining: ₹{max(0, total_target - total_saved):.2f}")
        print(f"Completed goals : {completed}")

    def export_csv(self):
        with REPORT_FILE.open("w", newline="", encoding="utf-8") as file:
            fields = ["name", "target_amount", "saved_amount", "remaining_amount",
                      "progress_percent", "deadline"]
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
                })
        print(f"Report exported to {REPORT_FILE}")


def read_amount(message):
    try:
        amount = float(input(message))
        if amount <= 0:
            raise ValueError
        return amount
    except ValueError:
        print("Please enter a valid amount greater than zero.")
        return None


def main():
    tracker = SavingsTracker()
    while True:
        print("\n===== MONTHLY SAVINGS GOAL TRACKER =====")
        print("1. Add a savings goal")
        print("2. Record a deposit")
        print("3. View all goals")
        print("4. View savings summary")
        print("5. Delete a goal")
        print("6. Export report to CSV")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            name = input("Enter goal name: ").strip()
            if not name:
                print("Goal name cannot be empty.")
                continue
            target = read_amount("Enter target amount (₹): ")
            if target is None:
                continue
            deadline = input("Enter target month/date (or press Enter to skip): ").strip()
            try:
                tracker.add_goal(name, target, deadline or "Not set")
                print("Savings goal added successfully.")
            except ValueError as error:
                print(error)

        elif choice == "2":
            name = input("Enter goal name: ").strip()
            amount = read_amount("Enter deposit amount (₹): ")
            if amount is None:
                continue
            try:
                goal = tracker.deposit(name, amount)
                print(f"Deposit recorded. Progress: {goal.progress:.1f}%")
                if goal.remaining_amount == 0:
                    print("Congratulations! This savings target is complete.")
            except ValueError as error:
                print(error)

        elif choice == "3":
            tracker.show_goals()

        elif choice == "4":
            tracker.show_summary()

        elif choice == "5":
            name = input("Enter the goal name to delete: ").strip()
            try:
                tracker.delete_goal(name)
                print("Goal deleted.")
            except ValueError as error:
                print(error)

        elif choice == "6":
            tracker.export_csv()
        elif choice == "7":
            tracker.save_data()
            print("Your savings goals are saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please select from 1 to 7.")


if __name__ == "__main__":
    main()
