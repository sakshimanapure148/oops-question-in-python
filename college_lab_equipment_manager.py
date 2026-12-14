import json
import os


class Equipment:
    def __init__(self, equipment_id, name, quantity):
        self.equipment_id = equipment_id
        self.name = name
        self.quantity = quantity
        self.available = quantity

    def show_details(self):
        print("ID:", self.equipment_id)
        print("Name:", self.name)
        print("Total quantity:", self.quantity)
        print("Available quantity:", self.available)
        print("------------------------")


class Issue:
    def __init__(self, issue_id, equipment_id, student_name, quantity):
        self.issue_id = issue_id
        self.equipment_id = equipment_id
        self.student_name = student_name
        self.quantity = quantity
        self.status = "Issued"

    def show_details(self):
        print("Issue ID:", self.issue_id)
        print("Equipment ID:", self.equipment_id)
        print("Student name:", self.student_name)
        print("Quantity:", self.quantity)
        print("Status:", self.status)
        print("------------------------")


class Lab:
    def __init__(self):
        self.equipment_list = []
        self.issue_list = []
        self.file_name = "lab_equipment_records.json"
        self.load_data()

    def find_equipment(self, equipment_id):
        for item in self.equipment_list:
            if item.equipment_id == equipment_id:
                return item
        return None

    def add_equipment(self):
        equipment_id = input("Enter equipment ID: ").strip()
        name = input("Enter equipment name: ").strip()

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Please enter a number.")
            return

        if equipment_id == "" or name == "" or quantity <= 0:
            print("Please enter correct details.")
            return

        if self.find_equipment(equipment_id):
            print("This ID is already used.")
            return

        item = Equipment(equipment_id, name, quantity)
        self.equipment_list.append(item)
        self.save_data()
        print("Equipment added.")

    def show_equipment(self):
        if len(self.equipment_list) == 0:
            print("No equipment added yet.")
            return

        for item in self.equipment_list:
            item.show_details()

    def issue_equipment(self):
        issue_id = input("Enter issue ID: ").strip()
        equipment_id = input("Enter equipment ID: ").strip()
        student_name = input("Enter student name: ").strip()

        try:
            quantity = int(input("Enter quantity to issue: "))
        except ValueError:
            print("Please enter a number.")
            return

        if issue_id == "" or student_name == "" or quantity <= 0:
            print("Please enter correct details.")
            return

        for issue in self.issue_list:
            if issue.issue_id == issue_id:
                print("This issue ID is already used.")
                return

        item = self.find_equipment(equipment_id)

        if item is None:
            print("Equipment not found.")
            return

        if item.available < quantity:
            print("Not enough items are available.")
            return

        new_issue = Issue(issue_id, equipment_id, student_name, quantity)
        self.issue_list.append(new_issue)
        item.available = item.available - quantity
        self.save_data()
        print("Equipment issued.")

    def return_equipment(self):
        issue_id = input("Enter issue ID: ").strip()

        for issue in self.issue_list:
            if issue.issue_id == issue_id and issue.status == "Issued":
                item = self.find_equipment(issue.equipment_id)

                if item is not None:
                    item.available = item.available + issue.quantity

                issue.status = "Returned"
                self.save_data()
                print("Equipment returned.")
                return

        print("Active issue record not found.")

    def search_issue(self):
        issue_id = input("Enter issue ID: ").strip()

        for issue in self.issue_list:
            if issue.issue_id == issue_id:
                issue.show_details()
                return

        print("Record not found.")

    def show_all_issues(self):
        if len(self.issue_list) == 0:
            print("No issue records found.")
            return

        for issue in self.issue_list:
            issue.show_details()

    def show_summary(self):
        total = 0
        available = 0
        active_issues = 0

        for item in self.equipment_list:
            total = total + item.quantity
            available = available + item.available

        for issue in self.issue_list:
            if issue.status == "Issued":
                active_issues = active_issues + 1

        print("\nLab Summary")
        print("Equipment types:", len(self.equipment_list))
        print("Total items:", total)
        print("Available items:", available)
        print("Issued items:", total - available)
        print("Active issue records:", active_issues)

    def save_data(self):
        data = {
            "equipment": [],
            "issues": []
        }

        for item in self.equipment_list:
            equipment_data = {
                "equipment_id": item.equipment_id,
                "name": item.name,
                "quantity": item.quantity,
                "available": item.available
            }
            data["equipment"].append(equipment_data)

        for issue in self.issue_list:
            issue_data = {
                "issue_id": issue.issue_id,
                "equipment_id": issue.equipment_id,
                "student_name": issue.student_name,
                "quantity": issue.quantity,
                "status": issue.status
            }
            data["issues"].append(issue_data)

        with open(self.file_name, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not os.path.exists(self.file_name):
            return

        try:
            with open(self.file_name, "r") as file:
                data = json.load(file)

            for item in data["equipment"]:
                equipment = Equipment(
                    item["equipment_id"],
                    item["name"],
                    item["quantity"]
                )
                equipment.available = item["available"]
                self.equipment_list.append(equipment)

            for item in data["issues"]:
                issue = Issue(
                    item["issue_id"],
                    item["equipment_id"],
                    item["student_name"],
                    item["quantity"]
                )
                issue.status = item["status"]
                self.issue_list.append(issue)

        except (ValueError, KeyError, TypeError):
            print("Could not read saved records.")


def show_menu():
    print("\n===== College Lab Equipment =====")
    print("1. Add equipment")
    print("2. Show equipment")
    print("3. Issue equipment")
    print("4. Return equipment")
    print("5. Search issue")
    print("6. Show all issue records")
    print("7. Show lab summary")
    print("8. Exit")


def main():
    lab = Lab()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            lab.add_equipment()
        elif choice == "2":
            lab.show_equipment()
        elif choice == "3":
            lab.issue_equipment()
        elif choice == "4":
            lab.return_equipment()
        elif choice == "5":
            lab.search_issue()
        elif choice == "6":
            lab.show_all_issues()
        elif choice == "7":
            lab.show_summary()
        elif choice == "8":
            print("Thank you. Your records are saved.")
            break
        else:
            print("Please choose a number from 1 to 8.")


if __name__ == "__main__":
    main()
