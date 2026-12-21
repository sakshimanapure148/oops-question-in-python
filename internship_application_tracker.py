import json
from datetime import datetime
from pathlib import Path


DATA_FILE = Path("internship_applications.json")


class Application:
    VALID_STATUSES = ["Applied", "Assessment", "Interview", "Selected", "Rejected"]

    def __init__(self, application_id, company, role, location, applied_date, status="Applied", interview_date="Not set", notes=""):
        self.application_id = application_id
        self.company = company
        self.role = role
        self.location = location
        self.applied_date = applied_date
        self.status = status
        self.interview_date = interview_date
        self.notes = notes

    def update_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            return False
        self.status = new_status
        return True

    def to_dict(self):
        return self.__dict__.copy()

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["application_id"], data["company"], data["role"],
            data["location"], data["applied_date"], data.get("status", "Applied"),
            data.get("interview_date", "Not set"), data.get("notes", "")
        )


class ApplicationTracker:
    def __init__(self):
        self.applications = []
        self.load_data()

    def next_id(self):
        return max((item.application_id for item in self.applications), default=100) + 1

    def add_application(self, company, role, location, applied_date):
        if not company.strip() or not role.strip():
            print("Company name and job role cannot be empty.")
            return
        application = Application(self.next_id(), company.strip(), role.strip(),
                                  location.strip() or "Not given", applied_date)
        self.applications.append(application)
        self.save_data()
        print(f"Application added. Your tracking ID is {application.application_id}.")

    def show_applications(self, records=None):
        records = self.applications if records is None else records
        if not records:
            print("No application records found.")
            return
        print("\n" + "-" * 92)
        print(f"{'ID':<6}{'Company':<22}{'Role':<24}{'Status':<16}{'Applied On':<14}")
        print("-" * 92)
        for item in records:
            print(f"{item.application_id:<6}{item.company[:20]:<22}{item.role[:22]:<24}"
                  f"{item.status:<16}{item.applied_date:<14}")
        print("-" * 92)

    def search_company(self, keyword):
        matches = [item for item in self.applications
                   if keyword.lower() in item.company.lower()]
        self.show_applications(matches)

    def update_application(self, application_id, new_status, interview_date, notes):
        application = next((item for item in self.applications
                            if item.application_id == application_id), None)
        if application is None:
            print("Tracking ID not found.")
            return
        if new_status not in Application.VALID_STATUSES:
            print("Choose a valid status.")
            return
        application.update_status(new_status)
        if interview_date.strip():
            application.interview_date = interview_date.strip()
        if notes.strip():
            application.notes = notes.strip()
        self.save_data()
        print("Application details updated.")

    def show_summary(self):
        print("\nAPPLICATION SUMMARY")
        print(f"Total applications: {len(self.applications)}")
        for status in Application.VALID_STATUSES:
            count = sum(item.status == status for item in self.applications)
            print(f"{status}: {count}")

    def save_data(self):
        data = [item.to_dict() for item in self.applications]
        try:
            DATA_FILE.write_text(json.dumps(data, indent=4), encoding="utf-8")
        except OSError as error:
            print(f"Could not save records: {error}")

    def load_data(self):
        if not DATA_FILE.exists():
            return
        try:
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            self.applications = [Application.from_dict(item) for item in data]
        except (OSError, json.JSONDecodeError, KeyError, TypeError) as error:
            print(f"Could not load saved records: {error}")


def read_date(message, allow_blank=False):
    while True:
        value = input(message).strip()
        if allow_blank and not value:
            return ""
        try:
            datetime.strptime(value, "%d-%m-%Y")
            return value
        except ValueError:
            print("Enter date in DD-MM-YYYY format.")


def main():
    tracker = ApplicationTracker()

    while True:
        print("\n===== INTERNSHIP APPLICATION TRACKER =====")
        print("1. Add new application")
        print("2. View all applications")
        print("3. Search by company")
        print("4. Update application status")
        print("5. View application summary")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            company = input("Company name: ")
            role = input("Job role: ")
            location = input("Location: ")
            applied_date = read_date("Applied date (DD-MM-YYYY): ")
            tracker.add_application(company, role, location, applied_date)

        elif choice == "2":
            tracker.show_applications()

        elif choice == "3":
            keyword = input("Enter company name to search: ").strip()
            tracker.search_company(keyword)

        elif choice == "4":
            try:
                application_id = int(input("Enter tracking ID: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            print("Available statuses:", ", ".join(Application.VALID_STATUSES))
            new_status = input("New status: ").strip().title()
            interview_date = read_date("Interview date (DD-MM-YYYY, press Enter to skip): ", True)
            notes = input("Follow-up note (press Enter to skip): ")
            tracker.update_application(application_id, new_status, interview_date, notes)

        elif choice == "5":
            tracker.show_summary()

        elif choice == "6":
            print("Your application records are saved. Good luck!")
            break

        else:
            print("Invalid option. Please choose from 1 to 6.")


if __name__ == "__main__":
    main()
