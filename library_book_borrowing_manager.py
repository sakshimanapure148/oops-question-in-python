import json
import os


class Book:
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies
        self.available = copies

    def show_details(self):
        print("\nBook ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Total copies:", self.copies)
        print("Available copies:", self.available)
        print("------------------------")


class BorrowRecord:
    def __init__(self, record_id, book_id, member_name):
        self.record_id = record_id
        self.book_id = book_id
        self.member_name = member_name
        self.status = "Borrowed"

    def show_details(self):
        print("\nRecord ID:", self.record_id)
        print("Book ID:", self.book_id)
        print("Member name:", self.member_name)
        print("Status:", self.status)
        print("------------------------")


class Library:
    def __init__(self):
        self.books = []
        self.records = []
        self.file_name = "library_book_records.json"
        self.load_data()

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def add_book(self):
        book_id = input("Enter book ID: ").strip()
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()

        try:
            copies = int(input("Enter number of copies: "))
        except ValueError:
            print("Please enter a valid number.")
            return

        if not book_id or not title or not author or copies <= 0:
            print("Please enter correct book details.")
            return

        if self.find_book(book_id):
            print("This book ID already exists.")
            return

        self.books.append(Book(book_id, title, author, copies))
        self.save_data()
        print("Book added to the library.")

    def show_books(self):
        if not self.books:
            print("No books are available in the library.")
            return

        for book in self.books:
            book.show_details()

    def search_book(self):
        search_text = input("Enter book title or author: ").strip().lower()

        if not search_text:
            print("Please enter a title or author name.")
            return

        found = False
        for book in self.books:
            if search_text in book.title.lower() or search_text in book.author.lower():
                book.show_details()
                found = True

        if not found:
            print("No matching book found.")

    def borrow_book(self):
        record_id = input("Enter borrow record ID: ").strip()
        book_id = input("Enter book ID: ").strip()
        member_name = input("Enter member name: ").strip()

        if not record_id or not book_id or not member_name:
            print("Please fill in all details.")
            return

        for record in self.records:
            if record.record_id == record_id:
                print("This record ID is already used.")
                return

        book = self.find_book(book_id)

        if book is None:
            print("Book not found.")
            return

        if book.available <= 0:
            print("No copies are currently available.")
            return

        book.available -= 1
        self.records.append(BorrowRecord(record_id, book_id, member_name))
        self.save_data()
        print("Book borrowed successfully.")

    def return_book(self):
        record_id = input("Enter borrow record ID: ").strip()

        for record in self.records:
            if record.record_id == record_id and record.status == "Borrowed":
                book = self.find_book(record.book_id)

                if book is not None:
                    book.available += 1

                record.status = "Returned"
                self.save_data()
                print("Book returned successfully.")
                return

        print("Active borrow record not found.")

    def show_records(self):
        if not self.records:
            print("No borrow records found.")
            return

        for record in self.records:
            record.show_details()

    def show_summary(self):
        total_copies = 0
        available_copies = 0
        active_records = 0

        for book in self.books:
            total_copies += book.copies
            available_copies += book.available

        for record in self.records:
            if record.status == "Borrowed":
                active_records += 1

        print("\n===== Library Summary =====")
        print("Book titles:", len(self.books))
        print("Total copies:", total_copies)
        print("Available copies:", available_copies)
        print("Borrowed copies:", total_copies - available_copies)
        print("Active borrow records:", active_records)

    def save_data(self):
        data = {"books": [], "records": []}

        for book in self.books:
            data["books"].append({
                "book_id": book.book_id,
                "title": book.title,
                "author": book.author,
                "copies": book.copies,
                "available": book.available
            })

        for record in self.records:
            data["records"].append({
                "record_id": record.record_id,
                "book_id": record.book_id,
                "member_name": record.member_name,
                "status": record.status
            })

        with open(self.file_name, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not os.path.exists(self.file_name):
            return

        try:
            with open(self.file_name, "r") as file:
                data = json.load(file)

            for item in data.get("books", []):
                book = Book(
                    item["book_id"],
                    item["title"],
                    item["author"],
                    item["copies"]
                )
                book.available = item["available"]
                self.books.append(book)

            for item in data.get("records", []):
                record = BorrowRecord(
                    item["record_id"],
                    item["book_id"],
                    item["member_name"]
                )
                record.status = item["status"]
                self.records.append(record)

        except (ValueError, KeyError, TypeError):
            print("Saved library records could not be loaded.")
        except OSError:
            print("Could not open the library data file.")


def show_menu():
    print("\n===== Library Book Manager =====")
    print("1. Add book")
    print("2. View all books")
    print("3. Search book")
    print("4. Borrow book")
    print("5. Return book")
    print("6. View borrow records")
    print("7. Library summary")
    print("8. Exit")


def main():
    library = Library()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.show_books()
        elif choice == "3":
            library.search_book()
        elif choice == "4":
            library.borrow_book()
        elif choice == "5":
            library.return_book()
        elif choice == "6":
            library.show_records()
        elif choice == "7":
            library.show_summary()
        elif choice == "8":
            print("Library records are saved. Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 8.")


if __name__ == "__main__":
    main()
