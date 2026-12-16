"""
Daily OOP Task: Campus Event Volunteer Management System

Manage volunteer registration, work duties, shift assignments,
attendance and discipline records for a college event.

Concepts: classes, objects, encapsulation, methods, validation,
lists, dictionaries, exception handling and JSON file handling.
"""

import json
import os


class Volunteer:
    def __init__(self, volunteer_id, name, phone, duty="Not assigned"):
        if not str(volunteer_id).strip():
            raise ValueError("Volunteer ID cannot be empty.")
        if not name.strip():
            raise ValueError("Volunteer name cannot be empty.")
        if not phone.isdigit() or len(phone) < 10:
            raise ValueError("Enter a valid phone number.")

        self.volunteer_id = str(volunteer_id).strip()
        self.name = name.strip()
        self.phone = phone.strip()
        self.duty = duty.strip() or "Not assigned"
        self.attendance = "Not marked"
        self.discipline = "Good"

    def update_duty(self, duty):
        if not duty.strip():
            raise ValueError("Duty details cannot be empty.")
        self.duty = duty.strip()
        print(f"Work duty updated for {self.name}.")

    def mark_attendance(self, status):
        allowed_status = ["Present", "Absent", "Late"]
        if status not in allowed_status:
            raise ValueError("Choose Present, Absent or Late.")
        self.attendance = status
        print(f"Attendance marked as {status} for {self.name}.")

    def update_discipline(self, note):
        if not note.strip():
            raise ValueError("Discipline note cannot be empty.")
        self.discipline = note.strip()
        print(f"Discipline record updated for {self.name}.")

    def show_details(self):
        print("\n----- VOLUNTEER DETAILS -----")
        print(f"ID          : {self.volunteer_id}")
        print(f"Name        : {self.name}")
        print(f"Phone       : {self.phone}")
        print(f"Work Duty   : {self.duty}")
        print(f"Attendance  : {self.attendance}")
        print(f"Discipline  : {self.discipline}")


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
        print(f"{volunteer.name} assigned to {self.event_name}.")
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
        print(f"Volunteers: {len(self.volunteers)}/{self.limit}")
        if self.volunteers:
            for volunteer in self.volunteers:
                print(f"- {volunteer.name} | Duty: {volunteer.duty}")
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

    def find_volunteer(self, volunteer_id):
        volunteer = self.volunteers.get(str(volunteer_id))
        if volunteer:
            return volunteer
        print("Volunteer ID not found.")
        return None

    def show_all_volunteers(self):
        if not self.volunteers:
            print("No volunteers registered yet.")
            return
        for volunteer in self.volunteers.values():
            volunteer.show_details()

    def show_all_shifts(self):
        if not self.shifts:
            print("No event shifts added yet.")
            return
        for shift in self.shifts.values():
            shift.show_details()

    def save_records(self):
        data = {
            "volunteers": [
                {
                    "id": v.volunteer_id,
                    "name": v.name,
                    "phone": v.phone,
                    "duty": v.duty,
                    "attendance": v.attendance,
                    "discipline": v.discipline
                }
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
            print("Volunteer records saved successfully.")
        except OSError as error:
            print(f"Could not save records: {error}")

    def load_records(self):
        if not os.path.exists(self.FILE_NAME):
            return
        try:
            with open(self.FILE_NAME, "r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data.get("volunteers", []):
                volunteer = Volunteer(
                    item["id"], item["name"], item["phone"],
                    item.get("duty", "Not assigned")
                )
                volunteer.attendance = item.get("attendance", "Not marked")
                volunteer.discipline = item.get("discipline", "Good")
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
        print("\n===== CAMPUS VOLUNTEER MANAGEMENT =====")
        print("1. Register volunteer")
        print("2. Add event shift")
        print("3. Assign volunteer to shift")
        print("4. Update volunteer work duty")
        print("5. Mark volunteer attendance")
        print("6. Update volunteer discipline record")
        print("7. View volunteer details")
        print("8. View all event shifts")
        print("9. Remove volunteer from a shift")
        print("10. Save records")
        print("11. Exit")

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
                volunteer = manager.find_volunteer(input("Volunteer ID: "))
                if volunteer:
                    volunteer.update_duty(input("Enter work duty: "))

            elif choice == "5":
                volunteer = manager.find_volunteer(input("Volunteer ID: "))
                if volunteer:
                    print("Attendance: Present / Absent / Late")
                    status = input("Enter attendance: ").strip().title()
                    volunteer.mark_attendance(status)

            elif choice == "6":
                volunteer = manager.find_volunteer(input("Volunteer ID: "))
                if volunteer:
                    note = input("Enter discipline note (example: Good teamwork): ")
                    volunteer.update_discipline(note)

            elif choice == "7":
                manager.show_all_volunteers()

            elif choice == "8":
                manager.show_all_shifts()

            elif choice == "9":
                shift = manager.shifts.get(input("Shift ID: ").strip())
                if shift:
                    shift.remove_volunteer(input("Volunteer ID: ").strip())
                else:
                    print("Shift ID not found.")

            elif choice == "10":
                manager.save_records()

            elif choice == "11":
                manager.save_records()
                print("Thanks for using Campus Volunteer Management!")
                break

            else:
                print("Please choose a number from 1 to 11.")

        except (ValueError, TypeError) as error:
            print(f"Invalid details: {error}")


if __name__ == "__main__":
    main()
