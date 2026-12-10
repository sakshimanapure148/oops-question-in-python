"""Campus Lost and Found Manager - menu-driven OOP project.

Features: report items, search, claim, close, update location, filters,
dashboard statistics and JSON file persistence.

Run: py campus_lost_and_found_manager.py
"""
import json
from datetime import date
from pathlib import Path


class LostFoundItem:
    VALID_TYPES = {"Lost", "Found"}
    VALID_STATUSES = {"Open", "Claimed", "Closed"}

    def __init__(self, item_id, item_name, category, location, report_type,
                 reporter_name, report_date=None, status="Open", claimed_by=None):
        self.item_id = int(item_id)
        self.item_name = self._text(item_name, "Item name")
        self.category = self._text(category, "Category")
        self.location = self._text(location, "Location")
        self.report_type = self._choice(report_type, self.VALID_TYPES, "Report type")
        self.reporter_name = self._text(reporter_name, "Reporter name")
        self.report_date = report_date or date.today().isoformat()
        self.status = self._choice(status, self.VALID_STATUSES, "Status")
        self.claimed_by = self._text(claimed_by, "Claimant name") if claimed_by else None

        if self.report_type == "Lost" and self.status == "Claimed":
            raise ValueError("A lost report cannot be marked as claimed.")
        if self.status == "Claimed" and not self.claimed_by:
            raise ValueError("A claimed item must have a claimant name.")

    @staticmethod
    def _text(value, label):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label} cannot be empty.")
        return value.strip()

    @staticmethod
    def _choice(value, choices, label):
        if not isinstance(value, str) or value.strip().title() not in choices:
            raise ValueError(f"{label} must be one of: {', '.join(sorted(choices))}.")
        return value.strip().title()

    def claim(self, claimant_name):
        if self.report_type != "Found":
            raise ValueError("Only found items can be claimed.")
        if self.status != "Open":
            raise ValueError(f"This report is already {self.status.lower()}.")
        self.claimed_by = self._text(claimant_name, "Claimant name")
        self.status = "Claimed"

    def update_location(self, location):
        if self.status != "Open":
            raise ValueError("Only open reports can be updated.")
        self.location = self._text(location, "Location")

    def close(self):
        if self.status != "Open":
            raise ValueError("Only open reports can be closed.")
        self.status = "Closed"

    def to_dict(self):
        return self.__dict__.copy()

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

    def display(self):
        print(f"#{self.item_id:03} | {self.report_type:<5} | {self.item_name} "
              f"| {self.category} | {self.location} | {self.status} "
              f"| By: {self.reporter_name} | {self.report_date}")
        if self.claimed_by:
            print(f"    Claimed by: {self.claimed_by}")


class CampusLostAndFound:
    def __init__(self, campus_name, storage_file="lost_found_records.json"):
        self.campus_name = LostFoundItem._text(campus_name, "Campus name")
        self.storage_file = Path(storage_file)
        self.items = []
        self.next_item_id = 1

    def add_report(self, name, category, location, report_type, reporter):
        # Create and validate before incrementing the ID.
        item = LostFoundItem(self.next_item_id, name, category, location,
                             report_type, reporter)
        self.items.append(item)
        self.next_item_id += 1
        return item

    def find_item(self, item_id):
        try:
            item_id = int(item_id)
        except (TypeError, ValueError):
            raise ValueError("Item ID must be a whole number.") from None
        for item in self.items:
            if item.item_id == item_id:
                return item
        raise LookupError(f"No report found with ID {item_id}.")

    def search(self, keyword):
        keyword = LostFoundItem._text(keyword, "Search keyword").casefold()
        fields = ("item_name", "category", "location", "reporter_name", "report_type")
        return [item for item in self.items
                if any(keyword in str(getattr(item, field)).casefold()
                       for field in fields)]

    def filter_reports(self, report_type=None, status=None):
        if report_type:
            report_type = LostFoundItem._choice(
                report_type, LostFoundItem.VALID_TYPES, "Report type")
        if status:
            status = LostFoundItem._choice(
                status, LostFoundItem.VALID_STATUSES, "Status")
        return [item for item in self.items
                if (not report_type or item.report_type == report_type)
                and (not status or item.status == status)]

    def save(self):
        data = {"campus_name": self.campus_name,
                "next_item_id": self.next_item_id,
                "items": [item.to_dict() for item in self.items]}
        self.storage_file.parent.mkdir(parents=True, exist_ok=True)
        temp = self.storage_file.with_suffix(self.storage_file.suffix + ".tmp")
        temp.write_text(json.dumps(data, indent=4), encoding="utf-8")
        temp.replace(self.storage_file)

    def load(self):
        if not self.storage_file.exists():
            return False
        try:
            data = json.loads(self.storage_file.read_text(encoding="utf-8"))
            records = [LostFoundItem.from_dict(row) for row in data["items"]]
            ids = [item.item_id for item in records]
            if any(value < 1 for value in ids) or len(ids) != len(set(ids)):
                raise ValueError("Saved records contain invalid or duplicate IDs.")
            self.items = records
            self.next_item_id = max(int(data.get("next_item_id", 1)),
                                    max(ids, default=0) + 1)
            return True
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise ValueError(f"Unable to load saved records: {error}") from error

    def summary(self):
        return {
            "Total reports": len(self.items),
            "Lost": sum(x.report_type == "Lost" for x in self.items),
            "Found": sum(x.report_type == "Found" for x in self.items),
            "Open": sum(x.status == "Open" for x in self.items),
            "Claimed": sum(x.status == "Claimed" for x in self.items),
            "Closed": sum(x.status == "Closed" for x in self.items),
        }

    def show_reports(self, records=None):
        records = self.items if records is None else records
        print(f"\n{self.campus_name} - LOST AND FOUND")
        print("-" * 100)
        if not records:
            print("No matching reports found.")
            return
        for item in records:
            item.display()

    def show_summary(self):
        print("\nREPORT DASHBOARD")
        print("-" * 30)
        for label, count in self.summary().items():
            print(f"{label:<16}: {count}")


def required_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field is required.")


def run_app():
    manager = CampusLostAndFound("Raisoni Campus")
    try:
        if manager.load():
            print(f"Loaded {len(manager.items)} saved report(s).")
    except ValueError as error:
        print(error)
        print("Starting with an empty list.")

    menu = {
        "1": "Add lost/found report", "2": "View all reports",
        "3": "Search reports", "4": "Claim a found item",
        "5": "Update item location", "6": "Close a report",
        "7": "Filter reports", "8": "View dashboard", "9": "Save and exit"
    }

    while True:
        print(f"\n{'=' * 38}\n{manager.campus_name.upper()}\n{'=' * 38}")
        for key, label in menu.items():
            print(f"{key}. {label}")
        choice = input("Choose (1-9): ").strip()

        try:
            if choice == "1":
                item = manager.add_report(
                    required_input("Item name: "),
                    required_input("Category: "),
                    required_input("Location: "),
                    required_input("Type (Lost/Found): "),
                    required_input("Your name: "))
                manager.save()
                print(f"Report saved. Your ID is {item.item_id}.")

            elif choice == "2":
                manager.show_reports()

            elif choice == "3":
                manager.show_reports(manager.search(input("Enter search keyword: ")))

            elif choice == "4":
                manager.find_item(input("Item ID: ")).claim(
                    required_input("Claimant name: "))
                manager.save()
                print("Item marked as claimed.")

            elif choice == "5":
                manager.find_item(input("Item ID: ")).update_location(
                    required_input("New location: "))
                manager.save()
                print("Location updated.")

            elif choice == "6":
                manager.find_item(input("Item ID: ")).close()
                manager.save()
                print("Report closed.")

            elif choice == "7":
                kind = input("Type Lost/Found (Enter to skip): ").strip() or None
                status = input("Status Open/Claimed/Closed (Enter to skip): ").strip() or None
                manager.show_reports(manager.filter_reports(kind, status))

            elif choice == "8":
                manager.show_summary()

            elif choice == "9":
                manager.save()
                print("All records saved. Goodbye!")
                break

            else:
                print("Invalid choice. Select a number from 1 to 9.")

        except (ValueError, LookupError) as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"File error: {error}")


if __name__ == "__main__":
    run_app()
