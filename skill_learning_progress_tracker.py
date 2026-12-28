"""
Task: Skill Learning Progress Tracker
Track skills, learning goals and practice sessions.
Includes weekly/monthly reports and CSV export.
"""

import csv
import json
import math
from datetime import date, datetime, timedelta
from pathlib import Path

DATA_FILE = Path("skill_learning_progress.json")
CSV_FILE = Path("skill_learning_report.csv")


class Skill:
    def __init__(self, name, goal_hours):
        self.name = name.strip()
        self.goal_hours = goal_hours
        self.sessions = []

    @property
    def total_minutes(self):
        return sum(session["minutes"] for session in self.sessions)

    @property
    def completed_hours(self):
        return self.total_minutes / 60

    @property
    def progress(self):
        return min(self.completed_hours / self.goal_hours * 100, 100)

    def add_session(self, topic, minutes, session_date):
        self.sessions.append({
            "topic": topic.strip(),
            "minutes": minutes,
            "date": session_date
        })

    def to_dict(self):
        return {
            "name": self.name,
            "goal_hours": self.goal_hours,
            "sessions": self.sessions
        }

    @classmethod
    def from_dict(cls, data):
        skill = cls(data["name"], float(data["goal_hours"]))
        skill.sessions = data.get("sessions", [])
        return skill

    def show_details(self):
        remaining = max(self.goal_hours - self.completed_hours, 0)
        status = "Completed" if self.completed_hours >= self.goal_hours else "In progress"
        print(f"\nSkill: {self.name}")
        print(f"Goal: {self.goal_hours:.1f} hours")
        print(f"Completed: {self.completed_hours:.2f} hours")
        print(f"Progress: {self.progress:.1f}%")
        print(f"Remaining: {remaining:.2f} hours")
        print(f"Sessions: {len(self.sessions)}")
        print(f"Status: {status}")


class SkillTracker:
    def __init__(self):
        self.skills = []
        self.load_data()

    @staticmethod
    def read_date(prompt, default_today=False):
        value = input(prompt).strip()
        if not value and default_today:
            return date.today().isoformat()
        try:
            chosen = datetime.strptime(value, "%Y-%m-%d").date()
            if chosen > date.today():
                print("Date cannot be in the future.")
                return None
            return chosen.isoformat()
        except ValueError:
            print("Enter date in YYYY-MM-DD format.")
            return None

    def find_skill(self, name):
        name = name.strip().casefold()
        return next((s for s in self.skills if s.name.casefold() == name), None)

    def choose_skill(self):
        if not self.skills:
            print("No skills available. Add a skill first.")
            return None
        self.show_skills()
        try:
            number = int(input("Choose skill number: "))
            if 1 <= number <= len(self.skills):
                return self.skills[number - 1]
        except ValueError:
            pass
        print("Please enter a valid skill number.")
        return None

    def add_skill(self):
        name = input("Enter skill name: ").strip()
        if not name:
            print("Skill name cannot be empty.")
            return
        if self.find_skill(name):
            print("This skill is already in your tracker.")
            return
        try:
            goal = float(input("Learning goal in hours: "))
            if not math.isfinite(goal) or goal <= 0:
                print("Goal must be a positive number.")
                return
        except ValueError:
            print("Enter a valid number.")
            return
        self.skills.append(Skill(name, goal))
        self.save_data()
        print(f"{name} added successfully.")

    def show_skills(self):
        if not self.skills:
            print("\nNo skills added yet.")
            return
        print("\n===== MY SKILLS =====")
        for number, skill in enumerate(self.skills, 1):
            print(
                f"{number}. {skill.name} | "
                f"{skill.completed_hours:.2f}/{skill.goal_hours:.2f} hours | "
                f"{skill.progress:.1f}%"
            )

    def record_practice(self):
        skill = self.choose_skill()
        if not skill:
            return
        try:
            minutes = int(input("Practice time in minutes: "))
            if minutes <= 0:
                print("Practice time must be greater than zero.")
                return
        except ValueError:
            print("Enter a whole number of minutes.")
            return
        topic = input("Topic covered: ").strip()
        if not topic:
            print("Topic cannot be empty.")
            return
        session_date = self.read_date(
            f"Practice date (YYYY-MM-DD, Enter for {date.today()}): ",
            default_today=True
        )
        if not session_date:
            return
        skill.add_session(topic, minutes, session_date)
        self.save_data()
        print(f"Practice saved for {skill.name}.")

    def show_history(self, skill):
        if not skill.sessions:
            print("No practice sessions recorded.")
            return
        print(f"\n===== {skill.name} HISTORY =====")
        for number, session in enumerate(skill.sessions, 1):
            print(
                f"{number}. {session['date']} | {session['topic']} | "
                f"{session['minutes']} minutes"
            )

    def search_skill(self):
        skill = self.find_skill(input("Enter skill name: "))
        if not skill:
            print("Skill not found.")
            return
        skill.show_details()
        self.show_history(skill)

    def update_goal(self):
        skill = self.find_skill(input("Enter skill name: "))
        if not skill:
            print("Skill not found.")
            return
        try:
            goal = float(input("New goal in hours: "))
            if not math.isfinite(goal) or goal <= 0:
                print("Goal must be a positive number.")
                return
        except ValueError:
            print("Enter a valid number.")
            return
        skill.goal_hours = goal
        self.save_data()
        print("Learning goal updated.")

    def edit_session(self):
        skill = self.choose_skill()
        if not skill or not skill.sessions:
            if skill:
                print("No sessions to edit.")
            return
        self.show_history(skill)
        try:
            number = int(input("Session number to edit: "))
            if not 1 <= number <= len(skill.sessions):
                print("Invalid session number.")
                return
            minutes = int(input("New duration in minutes: "))
            if minutes <= 0:
                print("Duration must be greater than zero.")
                return
        except ValueError:
            print("Enter valid numbers.")
            return
        topic = input("New topic: ").strip()
        if not topic:
            print("Topic cannot be empty.")
            return
        session_date = self.read_date("New date (YYYY-MM-DD): ")
        if not session_date:
            return
        skill.sessions[number - 1] = {
            "topic": topic,
            "minutes": minutes,
            "date": session_date
        }
        self.save_data()
        print("Practice session updated.")

    def delete_session(self):
        skill = self.choose_skill()
        if not skill or not skill.sessions:
            if skill:
                print("No sessions to delete.")
            return
        self.show_history(skill)
        try:
            number = int(input("Session number to delete: "))
            if not 1 <= number <= len(skill.sessions):
                print("Invalid session number.")
                return
        except ValueError:
            print("Enter a valid number.")
            return
        removed = skill.sessions.pop(number - 1)
        self.save_data()
        print(f"Removed session: {removed['topic']}.")

    def remove_skill(self):
        skill = self.find_skill(input("Skill name to remove: "))
        if not skill:
            print("Skill not found.")
            return
        confirm = input(f"Remove {skill.name} and its history? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("Removal cancelled.")
            return
        self.skills.remove(skill)
        self.save_data()
        print(f"{skill.name} removed.")

    def show_summary(self):
        if not self.skills:
            print("No learning activity to show.")
            return
        total_minutes = sum(s.total_minutes for s in self.skills)
        completed = sum(s.completed_hours >= s.goal_hours for s in self.skills)
        print("\n===== OVERALL LEARNING SUMMARY =====")
        print(f"Skills tracked: {len(self.skills)}")
        print(f"Practice time: {total_minutes // 60} hours {total_minutes % 60} minutes")
        print(f"Goals completed: {completed}")
        print(f"Goals in progress: {len(self.skills) - completed}")
        print("\nSkill-wise progress:")
        for skill in self.skills:
            status = "Goal completed" if skill.completed_hours >= skill.goal_hours else "In progress"
            print(f"- {skill.name}: {skill.progress:.1f}% ({status})")

    def show_practice_streak(self):
        if not self.skills:
            print("No skills available yet.")
            return

        practice_dates = {
            date.fromisoformat(session["date"])
            for skill in self.skills
            for session in skill.sessions
        }
        if not practice_dates:
            print("No practice sessions recorded yet.")
            return

        today = date.today()
        latest = max(practice_dates)
        if latest < today - timedelta(days=1):
            current_streak = 0
        else:
            current_streak = 0
            check_day = latest
            while check_day in practice_dates:
                current_streak += 1
                check_day -= timedelta(days=1)

        longest_streak = 0
        running_streak = 0
        previous_day = None
        for practice_day in sorted(practice_dates):
            if previous_day and practice_day == previous_day + timedelta(days=1):
                running_streak += 1
            else:
                running_streak = 1
            longest_streak = max(longest_streak, running_streak)
            previous_day = practice_day

        print("\\n===== PRACTICE STREAK =====")
        print(f"Current streak: {current_streak} day(s)")
        print(f"Longest streak: {longest_streak} day(s)")
        print(f"Days with practice: {len(practice_dates)}")
        print(f"Last practice: {latest}")

    def period_report(self, period):
        today = date.today()
        if period == "week":
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            heading = "THIS WEEK"
        else:
            start = today.replace(day=1)
            if today.month == 12:
                next_month = date(today.year + 1, 1, 1)
            else:
                next_month = date(today.year, today.month + 1, 1)
            end = next_month - timedelta(days=1)
            heading = "THIS MONTH"

        print(f"\n===== {heading} REPORT =====")
        total = 0
        found = False
        for skill in self.skills:
            minutes = 0
            for session in skill.sessions:
                session_day = date.fromisoformat(session["date"])
                if start <= session_day <= end:
                    minutes += session["minutes"]
            if minutes:
                found = True
                total += minutes
                print(f"- {skill.name}: {minutes // 60}h {minutes % 60}m")
        if not found:
            print("No practice sessions recorded in this period.")
        print(f"Total practice: {total // 60} hours {total % 60} minutes")
        print(f"Period: {start} to {end}")

    def custom_date_report(self):
        print("\\n===== CUSTOM DATE REPORT =====")
        start_text = self.read_date("Start date (YYYY-MM-DD): ")
        if not start_text:
            return
        end_text = self.read_date("End date (YYYY-MM-DD): ")
        if not end_text:
            return

        start = date.fromisoformat(start_text)
        end = date.fromisoformat(end_text)
        if start > end:
            print("Start date cannot be after end date.")
            return

        total_minutes = 0
        matched_sessions = 0
        for skill in self.skills:
            skill_minutes = 0
            for session in skill.sessions:
                session_day = date.fromisoformat(session["date"])
                if start <= session_day <= end:
                    skill_minutes += session["minutes"]
                    matched_sessions += 1
            if skill_minutes:
                total_minutes += skill_minutes
                print(
                    f"- {skill.name}: "
                    f"{skill_minutes // 60}h {skill_minutes % 60}m"
                )

        if matched_sessions == 0:
            print("No practice sessions found in this date range.")
        print(f"Sessions found: {matched_sessions}")
        print(
            f"Total practice: {total_minutes // 60} hours "
            f"{total_minutes % 60} minutes"
        )
        print(f"Period: {start} to {end}")

    def export_csv(self):
        try:
            with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["Skill", "Goal Hours", "Practice Date", "Topic", "Minutes"])
                for skill in self.skills:
                    for session in skill.sessions:
                        writer.writerow([
                            skill.name, skill.goal_hours, session["date"],
                            session["topic"], session["minutes"]
                        ])
            print(f"Report exported to {CSV_FILE.resolve()}")
        except OSError:
            print("Could not export the CSV report.")

    def save_data(self):
        try:
            temporary_file = DATA_FILE.with_suffix(".tmp")
            with temporary_file.open("w", encoding="utf-8") as file:
                json.dump([s.to_dict() for s in self.skills], file, indent=4)
            temporary_file.replace(DATA_FILE)
        except OSError:
            print("Could not save tracker data.")

    def load_data(self):
        if not DATA_FILE.exists():
            return
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Invalid data format")
            loaded = []
            for item in data:
                skill = Skill.from_dict(item)
                if not skill.name or skill.goal_hours <= 0:
                    raise ValueError("Invalid skill record")
                for session in skill.sessions:
                    session["minutes"] = int(session["minutes"])
                    if session["minutes"] <= 0:
                        raise ValueError("Invalid session duration")
                    date.fromisoformat(session["date"])
                    if not session["topic"].strip():
                        raise ValueError("Invalid session topic")
                loaded.append(skill)
            self.skills = loaded
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("Saved data could not be loaded. Check the JSON file.")
            self.skills = []


def main():
    tracker = SkillTracker()
    actions = {
        "1": tracker.add_skill,
        "2": tracker.record_practice,
        "3": tracker.show_skills,
        "4": tracker.search_skill,
        "5": tracker.update_goal,
        "6": tracker.remove_skill,
        "7": tracker.show_summary,
        "8": lambda: tracker.period_report("week"),
        "9": lambda: tracker.period_report("month"),
        "10": tracker.edit_session,
        "11": tracker.delete_session,
        "12": tracker.export_csv,
        "13": tracker.show_practice_streak,
        "14": tracker.custom_date_report
    }

    while True:
        print("\n===== SKILL LEARNING PROGRESS TRACKER =====")
        print("1. Add a skill")
        print("2. Record practice")
        print("3. View all skills")
        print("4. Search skill and view history")
        print("5. Update learning goal")
        print("6. Remove a skill")
        print("7. Overall learning summary")
        print("8. This week's report")
        print("9. This month's report")
        print("10. Edit a practice session")
        print("11. Delete a practice session")
        print("12. Export practice history to CSV")
        print("13. View practice streak")
        print("14. Custom date range report")
        print("15. Save and exit")

        choice = input("Choose an option (1-15): ").strip()
        if choice == "15":
            tracker.save_data()
            print("Progress saved. Keep learning!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Select a number from 1 to 15.")


if __name__ == "__main__":
    main()
