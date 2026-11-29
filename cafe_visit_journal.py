# Cafe Visit Journal - Python OOP Project

class Cafe:
    def __init__(self, name, city):
        self.name = name
        self.city = city

    def show_cafe(self):
        print(self.name + " - " + self.city)


class Visit:
    def __init__(self, cafe, date, rating, note):
        if rating < 1 or rating > 5:
            raise ValueError("Rating must be between 1 and 5.")

        self.cafe = cafe
        self.date = date
        self.rating = rating
        self.note = note

    def show_visit(self):
        print("\nCafe:", self.cafe.name)
        print("City:", self.cafe.city)
        print("Visit date:", self.date)
        print("Rating:", self.rating, "/ 5")
        print("Note:", self.note)


class CafeJournal:
    def __init__(self):
        self.visits = []

    def add_visit(self, visit):
        self.visits.append(visit)
        print("Cafe visit saved successfully!")

    def show_all_visits(self):
        if not self.visits:
            print("No cafe visits saved yet.")
            return

        for visit in self.visits:
            visit.show_visit()

    def search_cafe(self, cafe_name):
        found = False

        for visit in self.visits:
            if visit.cafe.name.lower() == cafe_name.lower():
                visit.show_visit()
                found = True

        if not found:
            print("Cafe not found in your journal.")

    def average_rating(self):
        if not self.visits:
            print("No ratings available.")
            return

        total = 0
        for visit in self.visits:
            total += visit.rating

        average = total / len(self.visits)
        print("Average cafe rating:", round(average, 1), "/ 5")


def main():
    journal = CafeJournal()

    cafe1 = Cafe("The Coffee House", "Nagpur")
    cafe2 = Cafe("River View Cafe", "Varanasi")

    visit1 = Visit(cafe1, "29-11-2026", 5, "Good coffee and peaceful place.")
    visit2 = Visit(cafe2, "15-11-2026", 4, "Nice view and relaxing atmosphere.")

    journal.add_visit(visit1)
    journal.add_visit(visit2)

    print("\nMy Cafe Visit Journal")
    journal.show_all_visits()

    print("\nSearch Cafe")
    journal.search_cafe("The Coffee House")

    print("\nRating Summary")
    journal.average_rating()


if __name__ == "__main__":
    main()
