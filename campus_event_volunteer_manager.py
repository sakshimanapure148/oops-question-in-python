"""
Daily OOP Task: Campus Event Volunteer Manager

A simple program to add volunteers, assign event shifts,
check shift details and save the records in a JSON file.

Concepts: classes, objects, encapsulation, lists, validation,
methods, exception handling and JSON file handling.
"""

import json
import os


class Volunteer:
    def __init__(self, volunteer_id, name, phone):
        if not str(volunteer_id).strip():
            raise ValueError("Volunteer ID cannot be empty.")
        if not name.strip():
            raise ValueError("Volunteer name cannot be empty.")
        if not phone.isdigit() or len(phone) < 10:
            raise ValueError("Enter a valid phone number.")

        self.volunteer_id = str(volunteer_id).strip()
        self.name = name.strip()
        self.phone = phone.strip()


class EventShift:
    def __init__(self, shift_id, event_name, time, limit):
        if not shift_id.strip() or not event_name.strip() or not time.strip():
            raise ValueError("Shift details cannot be empty.")
        if not isinstance(limit, int) or limit < 1:
            raise ValueError("Volunteer limit must be at least 1.")

        self.shift_id = shift_id.strip()
        self.event_name = event_name.strip()
        self.time = time.strip()
        self.limit = limit
        self.volunteers = []

    def add_volunteer(self, volunteer):
        if not isinstance(volunteer, Volunteer):
            raise TypeError("Please provide a Volunteer object.")

        if any(v.volunteer_id == volunteer.volunteer_id for v in self.volunteers):
            print("This volunteer is already assigned to this shift.")
            return False

        if len(self.volunteers) >= self.limit:
            print("This shift is full. Choose another shift.")
            return False

        self.volunteers.append(volunteer)
        print(f"{volunteer.name} added to {self.event_name}.")
        return True

    def remove_volunteer(self, volunteer_id):
        for volunteer in self.volunteers:
            if volunteer.volunteer_id == str(volunteer_id):
                self.volunteers.remove(volunteer)
                print(f"{volunteer.name} removed from the shift.")
                return True

        print("Volunteer not found in this shift.")
        return False

    def show_details(self):
        print("\n" + "=" * 42)
        print(f"Shift ID : {self.shift_id}")
        print(f"Event    : {self.event_name}")
        print(f"Time     : {self.time}")
        print(f"Seats    : {len(self.volunteers)}/{self.limit}")
        if self.volunteers:
            print("Volunteers:")
            for volunteer in self.volunteers:
                print(f"  {volunteer.volunteer_id} - {volunteer.name}")
        else:
            print("No volunteers assigned yet.")


class VolunteerManager:
    FILE_NAME = "campus_event_volunteers.json"

    def __init__(self):
        self.volunteers = {}
        self.shifts = {}
        self.load_records()

    def add_volunteer(self, volunteer):
        if volunteer.volunteer_id in self.volunteers:
            print("Volunteer ID already exists.")
            return False
        self.volunteers[volunteer.volunteer_id] = volunteer
        print("Volunteer registered successfully.")
        return True

    def add_shift(self, shift):
        if shift.shift_id in self.shifts:
            print("Shift ID already exists.")
            return False
        self.shifts[shift.shift_id] = shift
        print("Event shift added successfully.")
        return True

    def assign_volunteer(self, volunteer_id, shift_id):
        volunteer = self.volunteers.get(str(volunteer_id))
        shift = self.shifts.get(str(shift_id))

        if volunteer is None:
            print("Volunteer ID not found.")
            return
        if shift is None:
            print("Shift ID not found.")
            return

        shift.add_volunteer(volunteer)

    def show_all_shifts(self):
        if not self.shifts:
            print("No event shifts added yet.")
            return
        for shift in self.shifts.values():
            shift.show_details()

    def save_records(self):
        data = {
            "volunteers": [
                {"id": v.volunteer_id, "name": v.name, "phone": v.phone}
                for v in self.volunteers.values()
            ],
            "shifts": [
                {
                    "id": s.shift_id,
                    "event": s.event_name,
                    "time": s.time,
                    "limit": s.limit,
                    "volunteer_ids": [v.volunteer_id for v in s.volunteers]
                }
                for s in self.shifts.values()
            ]
        }

        try:
            with open(self.FILE_NAME, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
            print("Records saved successfully.")
        except OSError as error:
            print(f"Could not save records: {error}")

    def load_records(self):
        if not os.path.exists(self.FILE_NAME):
            return

        try:
            with open(self.FILE_NAME, "r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data.get("volunteers", []):
                volunteer = Volunteer(item["id"], item["name"], item["phone"])
                self.volunteers[volunteer.volunteer_id] = volunteer

            for item in data.get("shifts", []):
                shift = EventShift(
                    item["id"], item["event"], item["time"], item["limit"]
                )
                for volunteer_id in item.get("volunteer_ids", []):
                    volunteer = self.volunteers.get(str(volunteer_id))
                    if volunteer and len(shift.volunteers) < shift.limit:
                        shift.volunteers.append(volunteer)
                self.shifts[shift.shift_id] = shift

        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print(f"Could not load saved records: {error}")


def get_positive_number(message):
    while True:
        value = input(message).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Please enter a positive whole number.")


def main():
    manager = VolunteerManager()

    while True:
        print("\n===== CAMPUS EVENT VOLUNTEER DESK =====")
        print("1. Register volunteer")
        print("2. Add event shift")
        print("3. Assign volunteer to shift")
        print("4. Remove volunteer from shift")
        print("5. View all event shifts")
        print("6. Save records")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                volunteer = Volunteer(
                    input("Volunteer ID: "),
                    input("Volunteer name: "),
                    input("Phone number: ")
                )
                manager.add_volunteer(volunteer)

            elif choice == "2":
                shift = EventShift(
                    input("Shift ID: "),
                    input("Event name: "),
                    input("Shift time (example: 10 AM - 12 PM): "),
                    get_positive_number("Volunteer limit: ")
                )
                manager.add_shift(shift)

            elif choice == "3":
                manager.assign_volunteer(
                    input("Volunteer ID: ").strip(),
                    input("Shift ID: ").strip()
                )

            elif choice == "4":
                shift_id = input("Shift ID: ").strip()
                shift = manager.shifts.get(shift_id)
                if shift:
                    shift.remove_volunteer(input("Volunteer ID: ").strip())
                else:
                    print("Shift ID not found.")

            elif choice == "5":
                manager.show_all_shifts()

            elif choice == "6":
                manager.save_records()

            elif choice == "7":
                manager.save_records()
                print("Thanks for using Campus Event Volunteer Desk!")
                break

            else:
                print("Please choose a number from 1 to 7.")

        except (ValueError, TypeError) as error:
            print(f"Invalid details: {error}")


if __name__ == "__main__":
    main()
