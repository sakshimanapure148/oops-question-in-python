"""
Task: Job Interview Preparation Tracker
Organise interview questions, topics, revision dates and confidence levels.
"""

import csv
import json
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path("interview_prep_data.json")
CSV_FILE = Path("interview_prep_report.csv")
STATUSES = ("Not Started", "Practising", "Ready")


class InterviewQuestion:
    def __init__(self, topic, question, difficulty, status="Not Started",
                 confidence=1, revision_date=""):
        self.topic = topic.strip()
        self.question = question.strip()
        self.difficulty = difficulty
        self.status = status
        self.confidence = confidence
        self.revision_date = revision_date

    def update(self, status, confidence, revision_date):
        self.status = status
        self.confidence = confidence
        self.revision_date = revision_date

    def to_dict(self):
        return {
            "topic": self.topic,
            "question": self.question,
            "difficulty": self.difficulty,
            "status": self.status,
            "confidence": self.confidence,
            "revision_date": self.revision_date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["topic"], data["question"], data["difficulty"],
            data.get("status", "Not Started"),
            int(data.get("confidence", 1)),
            data.get("revision_date", ""),
        )


class InterviewPrepTracker:
    def __init__(self):
        self.questions = []
        self.load_data()

    @staticmethod
    def read_revision_date():
        value = input("Next revision date (YYYY-MM-DD, Enter to skip): ").strip()
        if not value:
            return ""
        try:
            chosen = datetime.strptime(value, "%Y-%m-%d").date()
            return chosen.isoformat()
        except ValueError:
            print("Enter a valid date in YYYY-MM-DD format.")
            return None

    def add_question(self):
        topic = input("Topic (Python, OOP, SQL, etc.): ").strip()
        question = input("Interview question: ").strip()
        if not topic or not question:
            print("Topic and question cannot be empty.")
            return

        difficulty = input("Difficulty (Easy/Medium/Hard): ").strip().title()
        if difficulty not in ("Easy", "Medium", "Hard"):
            print("Choose Easy, Medium or Hard.")
            return

        revision_date = self.read_revision_date()
        if revision_date is None:
            return

        self.questions.append(
            InterviewQuestion(topic, question, difficulty,
                              revision_date=revision_date)
        )
        self.save_data()
        print("Interview question added.")

    def show_questions(self, records=None):
        records = self.questions if records is None else records
        if not records:
            print("No interview questions found.")
            return
        print("\n===== INTERVIEW PREPARATION LIST =====")
        for number, item in enumerate(records, 1):
            revision = item.revision_date or "Not set"
            print(f"\n{number}. [{item.topic}] {item.question}")
            print(
                f"   Difficulty: {item.difficulty} | Status: {item.status} | "
                f"Confidence: {item.confidence}/5 | Revision: {revision}"
            )

    def search_questions(self):
        keyword = input("Search topic or question: ").strip().casefold()
        if not keyword:
            print("Enter a word to search.")
            return
        matches = [
            item for item in self.questions
            if keyword in item.topic.casefold()
            or keyword in item.question.casefold()
        ]
        self.show_questions(matches)

    def update_question(self):
        self.show_questions()
        if not self.questions:
            return
        try:
            number = int(input("\nQuestion number to update: "))
            if not 1 <= number <= len(self.questions):
                print("Invalid question number.")
                return
        except ValueError:
            print("Enter a valid whole number.")
            return

        status = input("Status (Not Started/Practising/Ready): ").strip().title()
        if status not in STATUSES:
            print("Choose Not Started, Practising or Ready.")
            return
        try:
            confidence = int(input("Confidence level (1-5): "))
            if not 1 <= confidence <= 5:
                print("Confidence must be between 1 and 5.")
                return
        except ValueError:
            print("Enter a whole number from 1 to 5.")
            return

        revision_date = self.read_revision_date()
        if revision_date is None:
            return
        self.questions[number - 1].update(status, confidence, revision_date)
        self.save_data()
        print("Preparation record updated.")

    def due_revisions(self):
        today = date.today()
        due = [
            item for item in self.questions
            if item.revision_date
            and date.fromisoformat(item.revision_date) <= today
            and item.status != "Ready"
        ]
        print("\n===== REVISION REMINDERS =====")
        if not due:
            print("No pending revisions due today.")
        else:
            self.show_questions(due)

    def show_summary(self):
        total = len(self.questions)
        if total == 0:
            print("Add some interview questions to see your summary.")
            return
        ready = sum(item.status == "Ready" for item in self.questions)
        practising = sum(item.status == "Practising" for item in self.questions)
        average = sum(item.confidence for item in self.questions) / total
        print("\n===== PREPARATION SUMMARY =====")
        print(f"Total questions: {total}")
        print(f"Not started: {total - ready - practising}")
        print(f"Practising: {practising}")
        print(f"Ready: {ready}")
        print(f"Average confidence: {average:.1f}/5")
        print(f"Readiness: {ready / total * 100:.1f}%")

        topics = {}
        for item in self.questions:
            topics[item.topic] = topics.get(item.topic, 0) + 1
        print("Questions by topic:")
        for topic, count in sorted(topics.items()):
            print(f"- {topic}: {count}")

    def export_csv(self):
        try:
            with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Topic", "Question", "Difficulty", "Status",
                    "Confidence", "Revision Date"
                ])
                for item in self.questions:
                    writer.writerow([
                        item.topic, item.question, item.difficulty,
                        item.status, item.confidence, item.revision_date
                    ])
            print(f"Report exported: {CSV_FILE.resolve()}")
        except OSError:
            print("Could not create the CSV report.")

    def save_data(self):
        try:
            temporary = DATA_FILE.with_suffix(".tmp")
            with temporary.open("w", encoding="utf-8") as file:
                json.dump([item.to_dict() for item in self.questions],
                          file, indent=4)
            temporary.replace(DATA_FILE)
        except OSError:
            print("Could not save preparation data.")

    def load_data(self):
        if not DATA_FILE.exists():
            return
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Expected a list of records.")

            loaded = []
            for record in data:
                item = InterviewQuestion.from_dict(record)
                if not item.topic or not item.question:
                    raise ValueError("Empty topic or question.")
                if item.difficulty not in ("Easy", "Medium", "Hard"):
                    raise ValueError("Invalid difficulty.")
                if item.status not in STATUSES:
                    raise ValueError("Invalid status.")
                if not 1 <= item.confidence <= 5:
                    raise ValueError("Invalid confidence.")
                if item.revision_date:
                    parsed = date.fromisoformat(item.revision_date)
                    if parsed.isoformat() != item.revision_date:
                        raise ValueError("Invalid revision date.")
                loaded.append(item)
            self.questions = loaded
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("Saved data could not be loaded. Check the JSON file.")
            self.questions = []


def main():
    tracker = InterviewPrepTracker()
    actions = {
        "1": tracker.add_question,
        "2": tracker.show_questions,
        "3": tracker.search_questions,
        "4": tracker.update_question,
        "5": tracker.due_revisions,
        "6": tracker.show_summary,
        "7": tracker.export_csv,
    }

    while True:
        print("\n===== JOB INTERVIEW PREPARATION TRACKER =====")
        print("1. Add an interview question")
        print("2. View all questions")
        print("3. Search by topic or question")
        print("4. Update preparation status")
        print("5. View revision reminders")
        print("6. View preparation summary")
        print("7. Export report to CSV")
        print("8. Save and exit")
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            tracker.save_data()
            print("Preparation saved. Keep practising!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Select a number from 1 to 8.")


if __name__ == "__main__":
    main()
