import json
import os
import tempfile


class Book:
    def __init__(self, book_id, title, author, copies, available=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies
        self.available = copies if available is None else available

    def show_details(self):
        print("\nBook ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Total copies:", self.copies)
        print("Available copies:", self.available)
        print("Borrowed copies:", self.copies - self.available)
        print("-" * 35)


class BorrowRecord:
    def __init__(self, record_id, book_id, member_name, status="Borrowed"):
        self.record_id = record_id
        self.book_id = book_id
        self.member_name = member_name
        self.status = status

    def show_details(self):
        print("\nRecord ID:", self.record_id)
        print("Book ID:", self.book_id)
        print("Member name:", self.member_name)
        print("Status:", self.status)
        print("-" * 35)


class Library:
    def __init__(self):
        self.books = []
        self.records = []
        self.file_name = "library_book_records.json"
        self.load_data()

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                return book
        return None

    def find_record(self, record_id):
        for record in self.records:
            if record.record_id.lower() == record_id.lower():
                return record
        return None

    def add_book(self):
        book_id = input("Enter book ID: ").strip()
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()

        if not book_id or not title or not author:
            print("Book ID, title and author are required.")
            return

        if self.find_book(book_id):
            print("This book ID already exists.")
            return

        try:
            copies = int(input("Enter number of copies: "))
            if copies <= 0:
                print("Copies must be greater than zero.")
                return
        except ValueError:
            print("Enter a valid whole number.")
            return

        book = Book(book_id, title, author, copies)
        self.books.append(book)

        if self.save_data():
            print("Book added successfully.")
        else:
            self.books.remove(book)
            print("Book could not be saved. Please try again.")

    def update_stock(self):
        book_id = input("Enter book ID: ").strip()
        book = self.find_book(book_id)

        if book is None:
            print("Book not found.")
            return

        try:
            extra_copies = int(input("Enter number of copies to add: "))
            if extra_copies <= 0:
                print("Enter a number greater than zero.")
                return
        except ValueError:
            print("Enter a valid whole number.")
            return

        old_total = book.copies
        old_available = book.available
        book.copies += extra_copies
        book.available += extra_copies

        if self.save_data():
            print("Book stock updated successfully.")
        else:
            book.copies = old_total
            book.available = old_available
            print("Stock update could not be saved.")

    def show_books(self):
        if not self.books:
            print("No books are available.")
            return

        for book in self.books:
            book.show_details()

    def search_book(self):
        search_text = input("Enter book title or author: ").strip().lower()

        if not search_text:
            print("Enter a title or author name.")
            return

        matches = [
            book for book in self.books
            if search_text in book.title.lower()
            or search_text in book.author.lower()
        ]

        if not matches:
            print("No matching book found.")
            return

        for book in matches:
            book.show_details()

    def borrow_book(self):
        record_id = input("Enter borrow record ID: ").strip()
        book_id = input("Enter book ID: ").strip()
        member_name = input("Enter member name: ").strip()

        if not record_id or not book_id or not member_name:
            print("Please fill in all details.")
            return

        if self.find_record(record_id):
            print("This borrow record ID is already used.")
            return

        book = self.find_book(book_id)

        if book is None:
            print("Book not found.")
            return

        if book.available == 0:
            print("No copies are currently available.")
            return

        record = BorrowRecord(record_id, book.book_id, member_name)
        book.available -= 1
        self.records.append(record)

        if self.save_data():
            print("Book borrowed successfully.")
        else:
            book.available += 1
            self.records.remove(record)
            print("Borrowing could not be saved.")

    def return_book(self):
        record_id = input("Enter borrow record ID: ").strip()
        record = self.find_record(record_id)

        if record is None or record.status != "Borrowed":
            print("Active borrow record not found.")
            return

        book = self.find_book(record.book_id)

        if book is None:
            print("The book linked to this record is missing.")
            return

        if book.available >= book.copies:
            print("Book stock is already at its full count. Check saved records.")
            return

        old_status = record.status
        book.available += 1
        record.status = "Returned"

        if self.save_data():
            print("Book returned successfully.")
        else:
            book.available -= 1
            record.status = old_status
            print("Return could not be saved.")

    def show_records(self):
        if not self.records:
            print("No borrowing records found.")
            return

        for record in self.records:
            record.show_details()

    def show_member_records(self):
        member_name = input("Enter member name: ").strip().lower()

        if not member_name:
            print("Enter a member name.")
            return

        matches = [
            record for record in self.records
            if member_name in record.member_name.lower()
        ]

        if not matches:
            print("No records found for this member.")
            return

        for record in matches:
            record.show_details()

    def show_summary(self):
        total_copies = sum(book.copies for book in self.books)
        available_copies = sum(book.available for book in self.books)
        active_records = sum(
            1 for record in self.records if record.status == "Borrowed"
        )

        print("\n===== Library Summary =====")
        print("Book titles:", len(self.books))
        print("Total copies:", total_copies)
        print("Available copies:", available_copies)
        print("Borrowed copies:", total_copies - available_copies)
        print("Active borrow records:", active_records)
        print("Returned records:", len(self.records) - active_records)

    def save_data(self):
        data = {
            "books": [
                {
                    "book_id": book.book_id,
                    "title": book.title,
                    "author": book.author,
                    "copies": book.copies,
                    "available": book.available
                }
                for book in self.books
            ],
            "records": [
                {
                    "record_id": record.record_id,
                    "book_id": record.book_id,
                    "member_name": record.member_name,
                    "status": record.status
                }
                for record in self.records
            ]
        }

        temp_name = None

        try:
            folder = os.path.dirname(os.path.abspath(self.file_name))

            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=folder,
                delete=False
            ) as file:
                json.dump(data, file, indent=4)
                temp_name = file.name

            os.replace(temp_name, self.file_name)
            return True

        except (OSError, TypeError, ValueError) as error:
            print("Could not save library data:", error)

            if temp_name and os.path.exists(temp_name):
                os.remove(temp_name)

            return False

    def load_data(self):
        if not os.path.exists(self.file_name):
            return

        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Invalid data format.")

            saved_books = data.get("books", [])
            saved_records = data.get("records", [])

            if not isinstance(saved_books, list) or not isinstance(saved_records, list):
                raise ValueError("Book or record data must be a list.")

            loaded_books = []
            loaded_records = []
            book_ids = set()
            record_ids = set()

            for item in saved_books:
                book_id = str(item["book_id"]).strip()
                title = str(item["title"]).strip()
                author = str(item["author"]).strip()
                copies = int(item["copies"])
                available = int(item["available"])

                if not book_id or not title or not author:
                    raise ValueError("A book has missing details.")

                if book_id.lower() in book_ids:
                    raise ValueError("Duplicate book ID found.")

                if copies <= 0 or available < 0 or available > copies:
                    raise ValueError("Invalid book copy count.")

                book_ids.add(book_id.lower())
                loaded_books.append(
                    Book(book_id, title, author, copies, available)
                )

            for item in saved_records:
                record_id = str(item["record_id"]).strip()
                book_id = str(item["book_id"]).strip()
                member_name = str(item["member_name"]).strip()
                status = item["status"]

                if not record_id or not member_name:
                    raise ValueError("A borrowing record has missing details.")

                if record_id.lower() in record_ids:
                    raise ValueError("Duplicate borrow record ID found.")

                if status not in ("Borrowed", "Returned"):
                    raise ValueError("Invalid borrowing status.")

                if book_id.lower() not in book_ids:
                    raise ValueError("A borrowing record refers to a missing book.")

                record_ids.add(record_id.lower())
                loaded_records.append(
                    BorrowRecord(record_id, book_id, member_name, status)
                )

            self.books = loaded_books
            self.records = loaded_records

        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print("Saved library data could not be loaded:", error)
            print("Please check the library_book_records.json file.")


def show_menu():
    print("\n========== LIBRARY BOOK MANAGER ==========")
    print("1. Add new book")
    print("2. View all books")
    print("3. Search book")
    print("4. Borrow a book")
    print("5. Return a book")
    print("6. View all borrowing records")
    print("7. View library summary")
    print("8. Add more copies to a book")
    print("9. Search member borrowing records")
    print("10. Exit")
    print("=" * 42)


def main():
    library = Library()

    while True:
        show_menu()
        choice = input("Choose an option (1-10): ").strip()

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
            library.update_stock()
        elif choice == "9":
            library.show_member_records()
        elif choice == "10":
            print("Library data is saved. Thank you!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 10.")


if __name__ == "__main__":
    main()
