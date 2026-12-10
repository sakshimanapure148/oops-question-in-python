"""
Campus Lost and Found Manager
-----------------------------
A small OOP project for recording lost and found items on a campus.
"""

from datetime import date


class LostFoundItem:
    """Stores the details and current status of one reported item."""

    next_item_id = 1

    def __init__(self, item_name, category, location, report_type, reporter_name):
        self.item_id = LostFoundItem.next_item_id
        LostFoundItem.next_item_id += 1

        self.item_name = self._required_text(item_name, "Item name")
        self.category = self._required_text(category, "Category")
        self.location = self._required_text(location, "Location")
        self.report_type = self._validate_report_type(report_type)
        self.reporter_name = self._required_text(reporter_name, "Reporter name")
        self.report_date = date.today().isoformat()
        self.status = "Open"
        self.claimed_by = None

    @staticmethod
    def _required_text(value, field_name):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field_name} cannot be empty.")
        return value.strip()

    @staticmethod
    def _validate_report_type(report_type):
        if not isinstance(report_type, str):
            raise ValueError("Report type must be Lost or Found.")

        cleaned_type = report_type.strip().title()
        if cleaned_type not in ("Lost", "Found"):
            raise ValueError("Report type must be Lost or Found.")
        return cleaned_type

    def mark_claimed(self, claimant_name):
        """Mark a found item as claimed after validating the claimant."""
        if self.report_type != "Found":
            raise ValueError("Only found items can be marked as claimed.")
        if self.status == "Claimed":
            raise ValueError("This item has already been claimed.")

        self.claimed_by = self._required_text(claimant_name, "Claimant name")
        self.status = "Claimed"

    def display(self):
        print(
            f"ID: {self.item_id} | {self.report_type}: {self.item_name} "
            f"| Category: {self.category} | Location: {self.location} "
            f"| Reported by: {self.reporter_name} | Date: {self.report_date} "
            f"| Status: {self.status}"
        )
        if self.claimed_by:
            print(f"   Claimed by: {self.claimed_by}")


class CampusLostAndFound:
    """Manages item reports and provides search and claim operations."""

    def __init__(self, campus_name):
        if not isinstance(campus_name, str) or not campus_name.strip():
            raise ValueError("Campus name cannot be empty.")
        self.campus_name = campus_name.strip()
        self.items = []

    def report_item(self, item_name, category, location, report_type, reporter_name):
        item = LostFoundItem(
            item_name, category, location, report_type, reporter_name
        )
        self.items.append(item)
        print(f"Report added successfully. Item ID: {item.item_id}")
        return item.item_id

    def find_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                return item
        raise LookupError(f"No item found with ID {item_id}.")

    def claim_item(self, item_id, claimant_name):
        item = self.find_item(item_id)
        item.mark_claimed(claimant_name)
        print(f"{item.item_name} has been marked as claimed.")

    def search_items(self, keyword):
        if not isinstance(keyword, str) or not keyword.strip():
            raise ValueError("Search keyword cannot be empty.")

        keyword = keyword.strip().casefold()
        matches = [
            item for item in self.items
            if keyword in item.item_name.casefold()
            or keyword in item.category.casefold()
            or keyword in item.location.casefold()
        ]
        return matches

    def show_items(self, report_type=None, status=None):
        filtered_items = self.items

        if report_type:
            report_type = LostFoundItem._validate_report_type(report_type)
            filtered_items = [
                item for item in filtered_items
                if item.report_type == report_type
            ]

        if status:
            status = status.strip().title()
            if status not in ("Open", "Claimed"):
                raise ValueError("Status must be Open or Claimed.")
            filtered_items = [
                item for item in filtered_items if item.status == status
            ]

        if not filtered_items:
            print("No matching item reports found.")
            return

        print(f"\n{self.campus_name} - Item Reports")
        print("-" * 75)
        for item in filtered_items:
            item.display()

    def show_summary(self):
        total = len(self.items)
        lost_count = sum(item.report_type == "Lost" for item in self.items)
        found_count = sum(item.report_type == "Found" for item in self.items)
        claimed_count = sum(item.status == "Claimed" for item in self.items)
        open_count = sum(item.status == "Open" for item in self.items)

        print("\nCampus Lost and Found Summary")
        print("-" * 32)
        print(f"Total reports : {total}")
        print(f"Lost reports  : {lost_count}")
        print(f"Found reports : {found_count}")
        print(f"Open reports  : {open_count}")
        print(f"Claimed items : {claimed_count}")


def demo():
    """Run a short example without requiring user input."""
    desk = CampusLostAndFound("Raisoni Campus")

    desk.report_item("Blue Water Bottle", "Bottle", "Library", "Lost", "Aarav")
    desk.report_item("Black Backpack", "Bag", "Computer Lab", "Found", "Meera")
    desk.report_item("Student ID Card", "ID Card", "Canteen", "Lost", "Riya")

    print("\nSearching for 'bag':")
    for item in desk.search_items("bag"):
        item.display()

    desk.claim_item(2, "Aarav")
    desk.show_items()
    desk.show_summary()


if __name__ == "__main__":
    demo()
