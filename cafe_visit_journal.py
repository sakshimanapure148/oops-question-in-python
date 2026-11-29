# Cafe Visit Journal

class Cafe:
    def __init__(self, name, city, rating):
        self.name = name
        self.city = city
        self.rating = rating

    def show_details(self):
        print("Cafe Name:", self.name)
        print("City:", self.city)
        print("Rating:", self.rating, "/ 5")


class CafeJournal:
    def __init__(self):
        self.cafes = []

    def add_cafe(self, cafe):
        if cafe.rating < 1 or cafe.rating > 5:
            print("Rating must be between 1 and 5.")
            return

        self.cafes.append(cafe)
        print("Cafe added successfully!")

    def show_cafes(self):
        if len(self.cafes) == 0:
            print("No cafes added yet.")
            return

        for cafe in self.cafes:
            print()
            cafe.show_details()

    def search_cafe(self, name):
        for cafe in self.cafes:
            if cafe.name.lower() == name.lower():
                cafe.show_details()
                return

        print("Cafe not found.")


def main():
    journal = CafeJournal()

    cafe1 = Cafe("The Coffee House", "Nagpur", 5)
    cafe2 = Cafe("River View Cafe", "Varanasi", 4)

    journal.add_cafe(cafe1)
    journal.add_cafe(cafe2)

    print("\nMy Cafe List")
    journal.show_cafes()

    print("\nSearch Result")
    journal.search_cafe("The Coffee House")


if __name__ == "__main__":
    main()
