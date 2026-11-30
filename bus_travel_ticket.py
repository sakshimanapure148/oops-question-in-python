class BusTicket:
    def __init__(self, passenger_name, from_city, to_city, ticket_price):
        self.passenger_name = passenger_name
        self.from_city = from_city
        self.to_city = to_city
        self.ticket_price = ticket_price

    def show_ticket(self):
        print("\n----- BUS TICKET -----")
        print("Passenger:", self.passenger_name)
        print("From:", self.from_city)
        print("To:", self.to_city)
        print("Ticket Price: Rs.", self.ticket_price)


class BusBooking:
    def __init__(self):
        self.tickets = []

    def book_ticket(self, ticket):
        if ticket.ticket_price <= 0:
            print("Please enter a valid ticket price.")
            return

        self.tickets.append(ticket)
        print("Ticket booked successfully!")

    def show_all_tickets(self):
        if not self.tickets:
            print("No tickets booked yet.")
            return

        for ticket in self.tickets:
            ticket.show_ticket()


if __name__ == "__main__":
    booking = BusBooking()

    ticket1 = BusTicket("Sakshi", "Nagpur", "Bhopal", 650)
    ticket2 = BusTicket("Aarav", "Nagpur", "Indore", 800)

    booking.book_ticket(ticket1)
    booking.book_ticket(ticket2)

    booking.show_all_tickets()
