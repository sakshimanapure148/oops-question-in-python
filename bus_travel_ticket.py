class BusTicket:
    def __init__(self, passenger_name, passenger_age, seat_number,
                 from_city, to_city, ticket_price):
        self.passenger_name = passenger_name
        self.passenger_age = passenger_age
        self.seat_number = seat_number
        self.from_city = from_city
        self.to_city = to_city
        self.ticket_price = ticket_price
        self.booking_id = 0

    def show_ticket(self):
        print("\n----- BUS TICKET -----")
        print("Booking ID:", self.booking_id)
        print("Passenger Name:", self.passenger_name)
        print("Passenger Age:", self.passenger_age)
        print("Seat Number:", self.seat_number)
        print("From:", self.from_city)
        print("To:", self.to_city)
        print("Ticket Price: Rs.", self.ticket_price)


class BusBooking:
    def __init__(self):
        self.tickets = []

    def book_ticket(self, ticket):
        if not ticket.passenger_name.strip():
            print("Passenger name cannot be empty.")
            return

        if ticket.passenger_age <= 0:
            print("Please enter a valid passenger age.")
            return

        if ticket.seat_number <= 0:
            print("Please enter a valid seat number.")
            return

        if ticket.from_city not in ["Mumbai", "Delhi"]:
            print("Starting city must be Mumbai or Delhi.")
            return

        if ticket.to_city not in ["Mumbai", "Delhi"] or ticket.from_city == ticket.to_city:
            print("Please select a valid Mumbai-Delhi route.")
            return

        if ticket.ticket_price < 1000 or ticket.ticket_price > 1200:
            print("Ticket price must be between Rs. 1000 and Rs. 1200.")
            return

        for booked_ticket in self.tickets:
            if booked_ticket.seat_number == ticket.seat_number:
                print("This seat is already booked.")
                return

        ticket.booking_id = len(self.tickets) + 1
        self.tickets.append(ticket)
        print("Ticket booked successfully! Booking ID:", ticket.booking_id)

    def show_all_tickets(self):
        if not self.tickets:
            print("No tickets booked yet.")
            return

        print("\nAll Booked Tickets:")
        for ticket in self.tickets:
            ticket.show_ticket()

    def search_ticket(self, passenger_name):
        for ticket in self.tickets:
            if ticket.passenger_name.lower() == passenger_name.lower():
                print("\nTicket found:")
                ticket.show_ticket()
                return

        print("No ticket found for", passenger_name)

    def show_total_collection(self):
        total = 0
        for ticket in self.tickets:
            total += ticket.ticket_price

        print("\nTotal Bookings:", len(self.tickets))
        print("Total Collection: Rs.", total)


if __name__ == "__main__":
    booking = BusBooking()

    ticket1 = BusTicket("Sakshi", 21, 1, "Mumbai", "Delhi", 1100)
    ticket2 = BusTicket("Aarav", 22, 2, "Delhi", "Mumbai", 1200)

    booking.book_ticket(ticket1)
    booking.book_ticket(ticket2)

    booking.show_all_tickets()
    booking.search_ticket("Sakshi")
    booking.show_total_collection()
