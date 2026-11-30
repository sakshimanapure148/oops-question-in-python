class BusTicket:
    def __init__(self, passenger_name, from_city, to_city, ticket_price):
        self.passenger_name = passenger_name
        self.from_city = from_city
        self.to_city = to_city
        self.ticket_price = ticket_price
        self.booking_id = 0

    def show_ticket(self):
        print("\n----- BUS TICKET -----")
        print("Booking ID:", self.booking_id)
        print("Passenger:", self.passenger_name)
        print("From:", self.from_city)
        print("To:", self.to_city)
        print("Ticket Price: Rs.", self.ticket_price)


class BusBooking:
    def __init__(self):
        self.tickets = []

    def book_ticket(self, ticket):
        if ticket.from_city not in ["Mumbai", "Delhi"]:
            print("Starting city must be Mumbai or Delhi.")
            return

        if ticket.to_city not in ["Mumbai", "Delhi"] or ticket.from_city == ticket.to_city:
            print("Please select a valid Mumbai-Delhi route.")
            return

        if ticket.ticket_price < 1000 or ticket.ticket_price > 1200:
            print("Ticket price must be between Rs. 1000 and Rs. 1200.")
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

    ticket1 = BusTicket("Sakshi", "Mumbai", "Delhi", 1100)
    ticket2 = BusTicket("Aarav", "Delhi", "Mumbai", 1200)

    booking.book_ticket(ticket1)
    booking.book_ticket(ticket2)

    booking.show_all_tickets()
    booking.search_ticket("Sakshi")
    booking.show_total_collection()
