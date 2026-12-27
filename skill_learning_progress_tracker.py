"""
Task: Skill Learning Progress Tracker

Manage skills, set learning goals and record daily practice sessions.
Data is saved locally in a JSON file.
"""

import json
from datetime import date, datetime
from pathlib import Path


DATA_FILE = Path("skill_learning_progress.json")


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
        if self.goal_hours <= 0:
            return 0
        return min((self.completed_hours / self.goal_hours) * 100, 100)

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
        skill = cls(data["name"], data["goal_hours"])
        skill.sessions = data.get("sessions", [])
        return skill

    def show_details(self):
        remaining = max(self.goal_hours - self.completed_hours, 0)
        print(f"\nSkill: {self.name}")
        print(f"Learning goal: {self.goal_hours:.1f} hours")
        print(f"Time completed: {self.completed_hours:.2f} hours")
        print(f"Progress: {self.progress:.1f}%")
        print(f"Hours remaining: {remaining:.2f}")
        print(f"Practice sessions: {len(self.sessions)}")


class SkillTracker:
    def __init__(self):
        self.skills = []
        self.load_data()

    def find_skill(self, name):
        name = name.strip().lower()
        for skill in self.skills:
            if skill.name.lower() == name:
                return skill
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
            goal = float(input("Set your learning goal (hours): "))
            if goal <= 0:
                print("Goal must be greater than zero.")
                return
        except ValueError:
            print("Please enter a valid number for the goal.")
            return

        self.skills.append(Skill(name, goal))
        self.save_data()
        print(f"{name} added successfully.")

    def show_skills(self):
        if not self.skills:
            print("\nNo skills added yet.")
            return

        print("\n===== MY SKILLS =====")
        for number, skill in enumerate(self.skills, start=1):
            print(
                f"{number}. {skill.name} | "
                f"{skill.completed_hours:.2f}/{skill.goal_hours:.2f} hours | "
                f"{skill.progress:.1f}%"
            )

    def record_practice(self):
        if not self.skills:
            print("Add a skill before recording practice.")
            return

        self.show_skills()
        try:
            choice = int(input("Choose skill number: "))
            if choice < 1 or choice > len(self.skills):
                print("Invalid skill number.")
                return
            minutes = int(input("Practice time in minutes: "))
            if minutes <= 0:
                print("Practice time must be greater than zero.")
                return
        except ValueError:
            print("Please enter valid numbers.")
            return

        topic = input("What did you learn today? ").strip()
        if not topic:
            print("Topic cannot be empty.")
            return

        session_date = input(
            f"Practice date (YYYY-MM-DD, Enter for {date.today()}): "
        ).strip()

        if not session_date:
            session_date = date.today().isoformat()
        else:
            try:
                parsed_date = datetime.strptime(session_date, "%Y-%m-%d").date()
                if parsed_date > date.today():
                    print("Practice date cannot be in the future.")
                    return
                session_date = parsed_date.isoformat()
            except ValueError:
                print("Date must be in YYYY-MM-DD format.")
                return

        skill = self.skills[choice - 1]
        skill.add_session(topic, minutes, session_date)
        self.save_data()
        print(f"Practice session saved for {skill.name}.")

    def search_skill(self):
        name = input("Enter skill name to search: ")
        skill = self.find_skill(name)
        if not skill:
            print("Skill not found.")
            return

        skill.show_details()
        if skill.sessions:
            print("\nPractice history:")
            for session in skill.sessions:
                print(
                    f"- {session['date']}: {session['topic']} "
                    f"({session['minutes']} minutes)"
                )

    def update_goal(self):
        name = input("Enter the skill name: ")
        skill = self.find_skill(name)
        if not skill:
            print("Skill not found.")
            return

        try:
            new_goal = float(input("Enter the new goal in hours: "))
            if new_goal <= 0:
                print("Goal must be greater than zero.")
                return
        except ValueError:
            print("Please enter a valid number.")
            return

        skill.goal_hours = new_goal
        self.save_data()
        print(f"Learning goal updated for {skill.name}.")

    def remove_skill(self):
        self.show_skills()
        if not self.skills:
            return

        name = input("Enter the skill name to remove: ")
        skill = self.find_skill(name)
        if not skill:
            print("Skill not found.")
            return

        self.skills.remove(skill)
        self.save_data()
        print(f"{skill.name} removed from your tracker.")

    def show_summary(self):
        if not self.skills:
            print("No learning activity to show.")
            return

        total_minutes = sum(skill.total_minutes for skill in self.skills)
        completed = sum(
            1 for skill in self.skills
            if skill.completed_hours >= skill.goal_hours
        )
        print("\n===== LEARNING SUMMARY =====")
        print(f"Skills tracked: {len(self.skills)}")
        print(f"Total practice time: {total_minutes // 60} hours "
              f"{total_minutes % 60} minutes")
        print(f"Goals completed: {completed}")
        print(f"Goals in progress: {len(self.skills) - completed}")

        print("\nSkill-wise progress:")
        for skill in self.skills:
            status = "Goal completed" if skill.completed_hours >= skill.goal_hours else "In progress"
            print(f"- {skill.name}: {skill.progress:.1f}% ({status})")

    def save_data(self):
        try:
            data = [skill.to_dict() for skill in self.skills]
            with DATA_FILE.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except OSError:
            print("Could not save the tracker data.")

    def load_data(self):
        if not DATA_FILE.exists():
            return
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
            self.skills = [Skill.from_dict(item) for item in data]
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("Saved data could not be loaded. Starting with an empty tracker.")
            self.skills = []


def main():
    tracker = SkillTracker()

    while True:
        print("\n===== SKILL LEARNING PROGRESS TRACKER =====")
        print("1. Add a skill")
        print("2. Record practice")
        print("3. View all skills")
        print("4. Search skill and view history")
        print("5. Update learning goal")
        print("6. Remove a skill")
        print("7. View learning summary")
        print("8. Exit")

        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            tracker.add_skill()
        elif choice == "2":
            tracker.record_practice()
        elif choice == "3":
            tracker.show_skills()
        elif choice == "4":
            tracker.search_skill()
        elif choice == "5":
            tracker.update_goal()
        elif choice == "6":
            tracker.remove_skill()
        elif choice == "7":
            tracker.show_summary()
        elif choice == "8":
            tracker.save_data()
            print("Your learning progress is saved. Keep learning!")
            break
        else:
            print("Invalid choice. Select a number from 1 to 8.")


if __name__ == "__main__":
    main()
