"""
Task: Personal Reading Challenge Tracker

A simple program to manage a reading list and track book progress.
OOP concepts: classes, objects, constructors, methods and encapsulation.
"""

class Book:
    def __init__(self, title, total_pages):
        self.title = title
        self.total_pages = total_pages
        self.pages_read = 0

    def update_progress(self, pages):
        if pages <= 0:
            print("Enter a number greater than 0.")
            return

        if self.pages_read + pages > self.total_pages:
            print("You cannot read more pages than the book has.")
            return

        self.pages_read += pages
        print(f"Progress updated for '{self.title}'.")

        if self.pages_read == self.total_pages:
            print("Congratulations! You completed this book.")

    def show_details(self):
        remaining = self.total_pages - self.pages_read
        percentage = (self.pages_read / self.total_pages) * 100

        print(f"\nBook: {self.title}")
        print(f"Pages read: {self.pages_read}/{self.total_pages}")
        print(f"Progress: {percentage:.1f}%")
        print(f"Pages remaining: {remaining}")
        print("Status: Completed" if remaining == 0 else "Status: In progress")


class ReadingChallenge:
    def __init__(self):
        self.books = []

    def add_book(self, title, total_pages):
        title = title.strip()

        if not title:
            print("Book title cannot be empty.")
            return

        if total_pages <= 0:
            print("Total pages must be greater than 0.")
            return

        if any(book.title.lower() == title.lower() for book in self.books):
            print("This book is already in your list.")
            return

        self.books.append(Book(title, total_pages))
        print(f"'{title}' added to your reading list.")

    def show_books(self):
        if not self.books:
            print("\nYour reading list is empty.")
            return

        print("\n===== MY READING LIST =====")
        for number, book in enumerate(self.books, start=1):
            print(
                f"{number}. {book.title} "
                f"({book.pages_read}/{book.total_pages} pages)"
            )

    def find_book(self, title):
        title = title.strip().lower()

        for book in self.books:
            if book.title.lower() == title:
                return book

        return None

    def search_book(self):
        if not self.books:
            print("\nYour reading list is empty.")
            return

        title = input("Enter the book title to search: ")
        book = self.find_book(title)

        if book:
            book.show_details()
        else:
            print("Book not found.")

    def update_book_progress(self):
        if not self.books:
            print("\nAdd a book before updating progress.")
            return

        self.show_books()

        try:
            choice = int(input("\nEnter book number: "))
            if choice < 1 or choice > len(self.books):
                print("Please choose a valid book number.")
                return

            pages = int(input("How many pages did you read today? "))
            self.books[choice - 1].update_progress(pages)

        except ValueError:
            print("Please enter numbers only.")

    def remove_book(self):
        if not self.books:
            print("\nThere are no books to remove.")
            return

        self.show_books()

        try:
            choice = int(input("\nEnter the book number to remove: "))
            if choice < 1 or choice > len(self.books):
                print("Please choose a valid book number.")
                return

            removed_book = self.books.pop(choice - 1)
            print(f"'{removed_book.title}' removed from your list.")

        except ValueError:
            print("Please enter a valid number.")

    def show_summary(self):
        if not self.books:
            print("\nNo reading activity yet.")
            return

        total_books = len(self.books)
        completed_books = sum(
            1 for book in self.books
            if book.pages_read == book.total_pages
        )
        total_pages = sum(book.total_pages for book in self.books)
        pages_read = sum(book.pages_read for book in self.books)
        percentage = (pages_read / total_pages) * 100

        print("\n===== READING CHALLENGE SUMMARY =====")
        print(f"Books added: {total_books}")
        print(f"Books completed: {completed_books}")
        print(f"Books in progress: {total_books - completed_books}")
        print(f"Total pages read: {pages_read}/{total_pages}")
        print(f"Overall reading progress: {percentage:.1f}%")


def main():
    challenge = ReadingChallenge()

    while True:
        print("\n===== PERSONAL READING CHALLENGE =====")
        print("1. Add a book")
        print("2. Update reading progress")
        print("3. View all books")
        print("4. View challenge summary")
        print("5. Search a book")
        print("6. Remove a book")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            title = input("Enter book title: ")
            try:
                total_pages = int(input("Enter total number of pages: "))
                challenge.add_book(title, total_pages)
            except ValueError:
                print("Please enter the total pages as a number.")

        elif choice == "2":
            challenge.update_book_progress()

        elif choice == "3":
            challenge.show_books()

        elif choice == "4":
            challenge.show_summary()

        elif choice == "5":
            challenge.search_book()

        elif choice == "6":
            challenge.remove_book()

        elif choice == "7":
            print("Keep reading. See you next time!")
            break

        else:
            print("Invalid choice. Please select from 1 to 7.")


if __name__ == "__main__":
    main()
