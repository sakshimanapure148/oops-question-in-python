import json
from datetime import datetime
from pathlib import Path


DATA_FILE = Path("internship_applications.json")
DATE_FORMAT = "%d-%m-%Y"


class Application:
    VALID_STATUSES = ["Applied", "Assessment", "Interview", "Selected", "Rejected"]

    def __init__(
        self, application_id, company, role, location, applied_date,
        status="Applied", interview_date="", follow_up_date="", notes=""
    ):
        self.application_id = application_id
        self.company = company
        self.role = role
        self.location = location
        self.applied_date = applied_date
        self.status = status
        self.interview_date = interview_date
        self.follow_up_date = follow_up_date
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
            data["application_id"],
            data["company"],
            data["role"],
            data.get("location", "Not given"),
            data["applied_date"],
            data.get("status", "Applied"),
            data.get("interview_date", ""),
            data.get("follow_up_date", ""),
            data.get("notes", "")
        )


class ApplicationTracker:
    def __init__(self):
        self.applications = []
        self.load_data()

    def next_id(self):
        return max(
            (item.application_id for item in self.applications),
            default=100
        ) + 1

    def find_application(self, application_id):
        return next(
            (item for item in self.applications
             if item.application_id == application_id),
            None
        )

    def add_application(self, company, role, location, applied_date):
        if not company.strip() or not role.strip():
            print("Company name and job role cannot be empty.")
            return

        application = Application(
            self.next_id(),
            company.strip(),
            role.strip(),
            location.strip() or "Not given",
            applied_date
        )
        self.applications.append(application)
        self.save_data()
        print(f"Application added. Tracking ID: {application.application_id}")

    def show_applications(self, records=None):
        records = self.applications if records is None else records

        if not records:
            print("No application records found.")
            return

        print("\n" + "-" * 105)
        print(
            f"{'ID':<6}{'Company':<21}{'Role':<23}"
            f"{'Status':<16}{'Applied On':<14}{'Follow-up':<14}"
        )
        print("-" * 105)

        for item in records:
            follow_up = item.follow_up_date or "Not set"
            print(
                f"{item.application_id:<6}"
                f"{item.company[:19]:<21}"
                f"{item.role[:21]:<23}"
                f"{item.status:<16}"
                f"{item.applied_date:<14}"
                f"{follow_up:<14}"
            )

        print("-" * 105)

    def search_applications(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            print("Please enter a company name or job role.")
            return

        matches = [
            item for item in self.applications
            if keyword in item.company.lower()
            or keyword in item.role.lower()
        ]
        self.show_applications(matches)

    def update_application(
        self, application_id, new_status, interview_date, follow_up_date, notes
    ):
        application = self.find_application(application_id)

        if application is None:
            print("Tracking ID not found.")
            return

        if new_status and not application.update_status(new_status):
            print("Choose a valid status.")
            return

        if interview_date:
            application.interview_date = interview_date

        if follow_up_date:
            application.follow_up_date = follow_up_date

        if notes:
            application.notes = notes

        self.save_data()
        print("Application details updated.")

    def show_follow_up_reminders(self):
        today = datetime.today().date()
        reminders = []

        for item in self.applications:
            if item.status in ["Selected", "Rejected"] or not item.follow_up_date:
                continue

            follow_up_day = datetime.strptime(
                item.follow_up_date, DATE_FORMAT
            ).date()

            if follow_up_day <= today:
                reminders.append(item)

        print("\nFOLLOW-UP REMINDERS")

        if not reminders:
            print("No follow-ups are due today.")
            return

        for item in reminders:
            follow_up_day = datetime.strptime(
                item.follow_up_date, DATE_FORMAT
            ).date()
            if follow_up_day < today:
                reminder_status = "Overdue"
            else:
                reminder_status = "Due today"

            print(
                f"ID: {item.application_id} | {item.company} | "
                f"{item.role} | {reminder_status} | "
                f"Date: {item.follow_up_date}"
            )

    def show_summary(self):
        print("\nAPPLICATION SUMMARY")
        print(f"Total applications: {len(self.applications)}")

        for status in Application.VALID_STATUSES:
            count = sum(
                item.status == status for item in self.applications
            )
            print(f"{status}: {count}")

    def save_data(self):
        data = [item.to_dict() for item in self.applications]

        try:
            DATA_FILE.write_text(
                json.dumps(data, indent=4),
                encoding="utf-8"
            )
        except OSError as error:
            print(f"Could not save records: {error}")

    def load_data(self):
        if not DATA_FILE.exists():
            return

        try:
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

            if not isinstance(data, list):
                raise ValueError("Saved data must be a list.")

            self.applications = [
                Application.from_dict(item) for item in data
            ]

        except (OSError, json.JSONDecodeError, KeyError,
                TypeError, ValueError) as error:
            print(f"Could not load saved records: {error}")


def read_date(message, allow_blank=False):
    while True:
        value = input(message).strip()

        if allow_blank and not value:
            return ""

        try:
            datetime.strptime(value, DATE_FORMAT)
            return value
        except ValueError:
            print("Enter a valid date in DD-MM-YYYY format.")


def read_tracking_id():
    try:
        return int(input("Enter tracking ID: ").strip())
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    tracker = ApplicationTracker()

    while True:
        print("\n===== INTERNSHIP APPLICATION TRACKER =====")
        print("1. Add new application")
        print("2. View all applications")
        print("3. Search by company or job role")
        print("4. Update application details")
        print("5. View follow-up reminders")
        print("6. View application summary")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            company = input("Company name: ")
            role = input("Job role: ")
            location = input("Location: ")
            applied_date = read_date("Applied date (DD-MM-YYYY): ")
            tracker.add_application(
                company, role, location, applied_date
            )

        elif choice == "2":
            tracker.show_applications()

        elif choice == "3":
            keyword = input("Enter company name or job role: ")
            tracker.search_applications(keyword)

        elif choice == "4":
            application_id = read_tracking_id()

            if application_id is None:
                continue

            application = tracker.find_application(application_id)

            if application is None:
                print("Tracking ID not found.")
                continue

            print("Available statuses:", ", ".join(Application.VALID_STATUSES))
            print("Press Enter to keep the current status.")
            new_status = input("New status: ").strip().title()

            interview_date = read_date(
                "Interview date (DD-MM-YYYY, Enter to skip): ", True
            )
            follow_up_date = read_date(
                "Follow-up date (DD-MM-YYYY, Enter to skip): ", True
            )
            notes = input("Follow-up note (Enter to skip): ").strip()

            tracker.update_application(
                application_id,
                new_status,
                interview_date,
                follow_up_date,
                notes
            )

        elif choice == "5":
            tracker.show_follow_up_reminders()

        elif choice == "6":
            tracker.show_summary()

        elif choice == "7":
            print("Your application records are saved. Good luck!")
            break

        else:
            print("Invalid option. Please choose from 1 to 7.")


if __name__ == "__main__":
    main()
