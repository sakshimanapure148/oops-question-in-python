import json
from pathlib import Path


class Equipment:
    def __init__(self, equipment_id, name, quantity):
        self.equipment_id = equipment_id
        self.name = name
        self.quantity = quantity
        self.available = quantity

    def display(self):
        print(
            f"ID: {self.equipment_id} | Name: {self.name} | "
            f"Total: {self.quantity} | Available: {self.available}"
        )


class IssueRecord:
    def __init__(self, issue_id, equipment_id, student_name, quantity):
        self.issue_id = issue_id
        self.equipment_id = equipment_id
        self.student_name = student_name
        self.quantity = quantity
        self.status = "Issued"

    def display(self):
        print(
            f"Issue ID: {self.issue_id} | Equipment ID: {self.equipment_id} | "
            f"Student: {self.student_name} | Quantity: {self.quantity} | "
            f"Status: {self.status}"
        )


class LabEquipmentManager:
    def __init__(self, file_name="lab_equipment_records.json"):
        self.file_name = Path(file_name)
        self.equipment_list = []
        self.issue_list = []
        self.load_records()

    def find_equipment(self, equipment_id):
        for equipment in self.equipment_list:
            if equipment.equipment_id == equipment_id:
                return equipment
        return None

    def add_equipment(self, equipment_id, name, quantity):
        if not equipment_id or not name.strip() or quantity <= 0:
            print("Enter a valid ID, name and quantity.")
            return

        if self.find_equipment(equipment_id):
            print("This equipment ID already exists.")
            return

        equipment = Equipment(equipment_id, name.strip(), quantity)
        self.equipment_list.append(equipment)
        self.save_records()
        print("Equipment added successfully.")

    def show_equipment(self):
        if not self.equipment_list:
            print("No equipment found.")
            return

        print("\n--- Lab Equipment ---")
        for equipment in self.equipment_list:
            equipment.display()

    def issue_equipment(self, issue_id, equipment_id, student_name, quantity):
        equipment = self.find_equipment(equipment_id)

        if not equipment:
            print("Equipment not found.")
            return

        if not student_name.strip() or quantity <= 0:
            print("Enter a valid student name and quantity.")
            return

        if equipment.available < quantity:
            print("Not enough equipment is available.")
            return

        for record in self.issue_list:
            if record.issue_id == issue_id:
                print("This issue ID already exists.")
                return

        record = IssueRecord(issue_id, equipment_id, student_name.strip(), quantity)
        self.issue_list.append(record)
        equipment.available -= quantity
        self.save_records()
        print("Equipment issued successfully.")

    def return_equipment(self, issue_id):
        for record in self.issue_list:
            if record.issue_id == issue_id and record.status == "Issued":
                equipment = self.find_equipment(record.equipment_id)
                if equipment:
                    equipment.available += record.quantity
                record.status = "Returned"
                self.save_records()
                print("Equipment returned successfully.")
                return

        print("Active issue record not found.")

    def search_issue(self, issue_id):
        for record in self.issue_list:
            if record.issue_id == issue_id:
                record.display()
                return
        print("Issue record not found.")

    def show_issues(self):
        if not self.issue_list:
            print("No issue records found.")
            return

        print("\n--- Issue Records ---")
        for record in self.issue_list:
            record.display()

    def show_summary(self):
        total_items = sum(item.quantity for item in self.equipment_list)
        available_items = sum(item.available for item in self.equipment_list)
        issued_items = total_items - available_items
        active_records = sum(
            1 for record in self.issue_list if record.status == "Issued"
        )

        print("\n--- Lab Summary ---")
        print("Different equipment:", len(self.equipment_list))
        print("Total items:", total_items)
        print("Available items:", available_items)
        print("Issued items:", issued_items)
        print("Active issue records:", active_records)

    def save_records(self):
        data = {
            "equipment": [
                {
                    "equipment_id": item.equipment_id,
                    "name": item.name,
                    "quantity": item.quantity,
                    "available": item.available,
                }
                for item in self.equipment_list
            ],
            "issues": [
                {
                    "issue_id": item.issue_id,
                    "equipment_id": item.equipment_id,
                    "student_name": item.student_name,
                    "quantity": item.quantity,
                    "status": item.status,
                }
                for item in self.issue_list
            ],
        }

        with self.file_name.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_records(self):
        if not self.file_name.exists():
            return

        try:
            with self.file_name.open("r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data.get("equipment", []):
                equipment = Equipment(
                    item["equipment_id"], item["name"], item["quantity"]
                )
                equipment.available = item["available"]
                self.equipment_list.append(equipment)

            for item in data.get("issues", []):
                record = IssueRecord(
                    item["issue_id"],
                    item["equipment_id"],
                    item["student_name"],
                    item["quantity"],
                )
                record.status = item["status"]
                self.issue_list.append(record)

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Saved data could not be read. Starting with empty records.")


def show_menu():
    print("\n===== College Lab Equipment Manager =====")
    print("1. Add equipment")
    print("2. View equipment")
    print("3. Issue equipment")
    print("4. Return equipment")
    print("5. Search issue record")
    print("6. View all issue records")
    print("7. View summary")
    print("8. Exit")


def main():
    manager = LabEquipmentManager()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            equipment_id = input("Enter equipment ID: ").strip()
            name = input("Enter equipment name: ")
            try:
                quantity = int(input("Enter total quantity: "))
                manager.add_equipment(equipment_id, name, quantity)
            except ValueError:
                print("Quantity must be a whole number.")

        elif choice == "2":
            manager.show_equipment()

        elif choice == "3":
            issue_id = input("Enter issue ID: ").strip()
            equipment_id = input("Enter equipment ID: ").strip()
            student_name = input("Enter student name: ")
            try:
                quantity = int(input("Enter quantity to issue: "))
                manager.issue_equipment(
                    issue_id, equipment_id, student_name, quantity
                )
            except ValueError:
                print("Quantity must be a whole number.")

        elif choice == "4":
            issue_id = input("Enter issue ID: ").strip()
            manager.return_equipment(issue_id)

        elif choice == "5":
            issue_id = input("Enter issue ID: ").strip()
            manager.search_issue(issue_id)

        elif choice == "6":
            manager.show_issues()

        elif choice == "7":
            manager.show_summary()

        elif choice == "8":
            print("Lab records saved. Thank you!")
            break

        else:
            print("Please select a valid option.")


if __name__ == "__main__":
    main()
