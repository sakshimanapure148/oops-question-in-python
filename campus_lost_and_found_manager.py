"""
Campus Lost and Found Manager
A beginner-friendly Python OOP project.

Run: py campus_lost_and_found_manager.py
"""

import json
from datetime import date


class LostFoundItem:
    """Stores details of one lost or found item."""

    def __init__(self, item_id, name, category, location, report_type, reporter):
        self.item_id = item_id
        self.name = name
        self.category = category
        self.location = location
        self.report_type = report_type
        self.reporter = reporter
        self.report_date = str(date.today())
        self.status = "Open"
        self.claimed_by = ""

    def claim_item(self, person_name):
        if self.report_type != "Found":
            print("Only found items can be claimed.")
        elif self.status != "Open":
            print("This item is not available.")
        elif not person_name.strip():
            print("Name cannot be empty.")
        else:
            self.claimed_by = person_name
            self.status = "Claimed"
            print("Item claimed successfully.")

    def update_location(self, new_location):
        if self.status != "Open":
            print("Only open reports can be updated.")
        elif not new_location.strip():
            print("Location cannot be empty.")
        else:
            self.location = new_location
            print("Location updated successfully.")

    def close_report(self):
        if self.status == "Open":
            self.status = "Closed"
            print("Report closed.")
        else:
            print("This report is already closed or claimed.")

    def show_details(self):
        print("-" * 55)
        print("Item ID      :", self.item_id)
        print("Item Name    :", self.name)
        print("Category     :", self.category)
        print("Location     :", self.location)
        print("Report Type  :", self.report_type)
        print("Reported By  :", self.reporter)
        print("Date         :", self.report_date)
        print("Status       :", self.status)
        if self.claimed_by:
            print("Claimed By   :", self.claimed_by)


class CampusLostAndFound:
    """Manages all item reports."""

    def __init__(self, campus_name):
        self.campus_name = campus_name
        self.items = []
        self.next_id = 1
        self.file_name = "lost_found_records.json"

    def add_report(self, name, category, location, report_type, reporter):
        if not name.strip() or not category.strip() or not location.strip() or not reporter.strip():
            print("Please fill in all details.")
            return

        report_type = report_type.strip().title()
        if report_type != "Lost" and report_type != "Found":
            print("Report type must be Lost or Found.")
            return

        item = LostFoundItem(
            self.next_id, name, category, location, report_type, reporter
        )
        self.items.append(item)
        print("Report added. Your Item ID is:", self.next_id)
        self.next_id += 1
        self.save_data()

    def find_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                return item
        return None

    def search_items(self, keyword):
        found = False
        keyword = keyword.lower()

        for item in self.items:
            if (keyword in item.name.lower()
                    or keyword in item.category.lower()
                    or keyword in item.location.lower()
                    or keyword in item.reporter.lower()):
                item.show_details()
                found = True

        if not found:
            print("No matching item found.")

    def show_all_items(self):
        if len(self.items) == 0:
            print("No reports available.")
            return

        print("\n", self.campus_name, "- ALL REPORTS")
        for item in self.items:
            item.show_details()

    def show_summary(self):
        lost = 0
        found = 0
        open_items = 0
        claimed = 0
        closed = 0

        for item in self.items:
            if item.report_type == "Lost":
                lost += 1
            else:
                found += 1

            if item.status == "Open":
                open_items += 1
            elif item.status == "Claimed":
                claimed += 1
            else:
                closed += 1

        print("\n----- REPORT SUMMARY -----")
        print("Total Reports :", len(self.items))
        print("Lost Items    :", lost)
        print("Found Items   :", found)
        print("Open Reports  :", open_items)
        print("Claimed Items :", claimed)
        print("Closed Reports:", closed)

    def save_data(self):
        data = []

        for item in self.items:
            item_data = {
                "item_id": item.item_id,
                "name": item.name,
                "category": item.category,
                "location": item.location,
                "report_type": item.report_type,
                "reporter": item.reporter,
                "report_date": item.report_date,
                "status": item.status,
                "claimed_by": item.claimed_by
            }
            data.append(item_data)

        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.items = []
            for item_data in data:
                item = LostFoundItem(
                    item_data["item_id"],
                    item_data["name"],
                    item_data["category"],
                    item_data["location"],
                    item_data["report_type"],
                    item_data["reporter"]
                )
                item.report_date = item_data["report_date"]
                item.status = item_data["status"]
                item.claimed_by = item_data["claimed_by"]
                self.items.append(item)

            if self.items:
                self.next_id = max(item.item_id for item in self.items) + 1

            print("Previous records loaded.")
        except FileNotFoundError:
            print("No previous records found. Starting a new list.")
        except (json.JSONDecodeError, KeyError, TypeError):
            print("Saved data could not be read. Starting a new list.")


def run_app():
    manager = CampusLostAndFound("Raisoni Campus")
    manager.load_data()

    while True:
        print("\n===== CAMPUS LOST AND FOUND =====")
        print("1. Add Lost/Found Report")
        print("2. View All Reports")
        print("3. Search Item")
        print("4. Claim Found Item")
        print("5. Update Item Location")
        print("6. Close Report")
        print("7. Show Summary")
        print("8. Save and Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Item name: ").strip()
            category = input("Category: ").strip()
            location = input("Location: ").strip()
            report_type = input("Report type (Lost/Found): ").strip()
            reporter = input("Your name: ").strip()
            manager.add_report(name, category, location, report_type, reporter)

        elif choice == "2":
            manager.show_all_items()

        elif choice == "3":
            keyword = input("Enter item name, category or location: ").strip()
            if keyword:
                manager.search_items(keyword)
            else:
                print("Please enter a search word.")

        elif choice == "4":
            try:
                item_id = int(input("Enter Item ID: "))
                item = manager.find_item(item_id)
                if item:
                    person = input("Claimant name: ").strip()
                    item.claim_item(person)
                    manager.save_data()
                else:
                    print("Item ID not found.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            try:
                item_id = int(input("Enter Item ID: "))
                item = manager.find_item(item_id)
                if item:
                    new_location = input("Enter new location: ").strip()
                    item.update_location(new_location)
                    manager.save_data()
                else:
                    print("Item ID not found.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "6":
            try:
                item_id = int(input("Enter Item ID: "))
                item = manager.find_item(item_id)
                if item:
                    item.close_report()
                    manager.save_data()
                else:
                    print("Item ID not found.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "7":
            manager.show_summary()

        elif choice == "8":
            manager.save_data()
            print("Data saved. Thank you!")
            break

        else:
            print("Invalid choice. Please select 1 to 8.")


if __name__ == "__main__":
    run_app()
