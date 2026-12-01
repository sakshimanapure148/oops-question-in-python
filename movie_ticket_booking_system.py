class Movie:
    def __init__(self, name, show_time, ticket_price, available_seats):
        self.name = name
        self.show_time = show_time
        self.ticket_price = ticket_price
        self.available_seats = available_seats


class Booking:
    booking_count = 0

    def __init__(self, customer_name, movie, seats):
        self.customer_name = customer_name
        self.movie = movie
        self.seats = seats
        Booking.booking_count += 1
        self.booking_id = Booking.booking_count

    def total_price(self):
        return self.seats * self.movie.ticket_price

    def display_ticket(self):
        print("\n--- Movie Ticket ---")
        print("Booking ID:", self.booking_id)
        print("Customer:", self.customer_name)
        print("Movie:", self.movie.name)
        print("Show Time:", self.movie.show_time)
        print("Seats:", self.seats)
        print("Total Price: Rs.", self.total_price())


class Cinema:
    def __init__(self):
        self.movies = [
            Movie("3 Idiots", "06:00 PM", 180, 30),
            Movie("Chhichhore", "09:00 PM", 200, 25),
            Movie("Dangal", "03:00 PM", 150, 20)
        ]
        self.bookings = []

    def show_movies(self):
        print("\nAvailable Movies")
        for index, movie in enumerate(self.movies, start=1):
            print(f"{index}. {movie.name} | {movie.show_time} | "
                  f"Rs. {movie.ticket_price} | Seats: {movie.available_seats}")

    def book_ticket(self):
        self.show_movies()

        try:
            choice = int(input("\nChoose movie number: "))
            if choice < 1 or choice > len(self.movies):
                print("Invalid movie choice.")
                return

            movie = self.movies[choice - 1]
            customer = input("Enter customer name: ").strip()
            seats = int(input("Enter number of seats: "))

            if not customer:
                print("Customer name cannot be empty.")
            elif seats <= 0:
                print("Please enter at least one seat.")
            elif seats > movie.available_seats:
                print("Not enough seats available.")
            else:
                booking = Booking(customer, movie, seats)
                movie.available_seats -= seats
                self.bookings.append(booking)
                booking.display_ticket()
                print("Booking successful!")

        except ValueError:
            print("Please enter a valid number.")

    def show_bookings(self):
        if not self.bookings:
            print("\nNo bookings found.")
            return

        print("\nAll Bookings")
        for booking in self.bookings:
            booking.display_ticket()

    def show_collection(self):
        total = sum(booking.total_price() for booking in self.bookings)
        print("\nTotal Collection: Rs.", total)


def main():
    cinema = Cinema()

    while True:
        print("\n===== CINEMA TICKET BOOKING =====")
        print("1. Show Movies")
        print("2. Book Ticket")
        print("3. View All Bookings")
        print("4. View Total Collection")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            cinema.show_movies()
        elif choice == "2":
            cinema.book_ticket()
        elif choice == "3":
            cinema.show_bookings()
        elif choice == "4":
            cinema.show_collection()
        elif choice == "5":
            print("Thank you for using Cinema Booking System!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
