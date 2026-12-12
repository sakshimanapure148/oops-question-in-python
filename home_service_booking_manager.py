"""
Home Service Booking Manager
A beginner-friendly Python OOP mini-project.

Concepts:
- Classes and objects
- Encapsulation with properties
- Composition (Booking uses a Service)
- Validation and exception handling
- Date handling and Decimal calculations

Run:
    python home_service_booking_manager.py
    py home_service_booking_manager.py
"""

from datetime import date
from decimal import Decimal, InvalidOperation


class Service:
    """Stores information about one home service."""

    def __init__(self, service_id, name, base_price, duration_hours):
        if not isinstance(service_id, str) or not service_id.strip():
            raise ValueError("Service ID cannot be empty.")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Service name cannot be empty.")

        try:
            price = Decimal(str(base_price))
            duration = Decimal(str(duration_hours))
        except (InvalidOperation, ValueError):
            raise ValueError("Price and duration must be valid numbers.") from None

        if not price.is_finite() or price <= 0:
            raise ValueError("Service price must be greater than zero.")
        if not duration.is_finite() or duration <= 0:
            raise ValueError("Duration must be greater than zero.")

        self.service_id = service_id.strip().upper()
        self.name = name.strip().title()
        self._base_price = price
        self.duration_hours = duration

    @property
    def base_price(self):
        """Return the service's base price."""
        return self._base_price

    def show_details(self):
        return (
            f"{self.service_id} | {self.name} | "
            f"Rs. {self.base_price:.2f} | {self.duration_hours:g} hour(s)"
        )


class Booking:
    """Represents a customer's booking for a home service."""

    VALID_STATUSES = ("Booked", "Completed", "Cancelled")

    def __init__(self, booking_id, customer_name, address, service, booking_date):
        if not isinstance(customer_name, str) or not customer_name.strip():
            raise ValueError("Customer name cannot be empty.")
        if not isinstance(address, str) or not address.strip():
            raise ValueError("Address cannot be empty.")
        if not isinstance(service, Service):
            raise TypeError("A valid Service object is required.")
        if not isinstance(booking_date, date):
            raise TypeError("Booking date must be a date object.")
        if booking_date < date.today():
            raise ValueError("Booking date cannot be in the past.")

        self.booking_id = booking_id
        self.customer_name = customer_name.strip().title()
        self.address = address.strip()
        self.service = service
        self.booking_date = booking_date
        self._status = "Booked"

    @property
    def status(self):
        return self._status

    @property
    def total_amount(self):
        return self.service.base_price

    def update_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError("Status must be Booked, Completed or Cancelled.")
        if self.status != "Booked":
            raise ValueError("Only active bookings can change status.")
        self._status = new_status

    def show_details(self):
        print("-" * 48)
        print(f"Booking ID   : {self.booking_id}")
        print(f"Customer     : {self.customer_name}")
        print(f"Address      : {self.address}")
        print(f"Service      : {self.service.name}")
        print(f"Booking Date : {self.booking_date:%d %b %Y}")
        print(f"Amount       : Rs. {self.total_amount:.2f}")
        print(f"Status       : {self.status}")


class BookingManager:
    """Manages available services and customer bookings."""

    def __init__(self):
        self._services = {}
        self._bookings = {}
        self._next_booking_id = 1

    def add_service(self, service):
        if not isinstance(service, Service):
            raise TypeError("Only Service objects can be added.")
        if service.service_id in self._services:
            raise ValueError("A service with this ID already exists.")

        self._services[service.service_id] = service
        print(f"{service.name} service added successfully.")

    def show_services(self):
        print("\n========== AVAILABLE SERVICES ==========")
        if not self._services:
            print("No services are available.")
            return

        for service in self._services.values():
            print(service.show_details())

    def book_service(self, service_id, customer_name, address, booking_date):
        if not isinstance(service_id, str) or not service_id.strip():
            raise ValueError("Enter a valid service ID.")

        key = service_id.strip().upper()
        service = self._services.get(key)

        if service is None:
            raise ValueError(f"No service found with ID {key}.")

        booking = Booking(
            self._next_booking_id,
            customer_name,
            address,
            service,
            booking_date,
        )
        self._bookings[self._next_booking_id] = booking
        self._next_booking_id += 1

        print("\nBooking confirmed successfully!")
        booking.show_details()
        return booking

    def find_booking(self, booking_id):
        return self._bookings.get(booking_id)

    def update_booking_status(self, booking_id, new_status):
        booking = self.find_booking(booking_id)
        if booking is None:
            raise ValueError("Booking ID was not found.")

        booking.update_status(new_status.strip().title())
        print(f"Booking {booking_id} status updated to {booking.status}.")

    def show_all_bookings(self):
        print("\n========== ALL BOOKINGS ==========")
        if not self._bookings:
            print("No bookings have been made.")
            return

        for booking in self._bookings.values():
            booking.show_details()

    def show_summary(self):
        total = len(self._bookings)
        booked = sum(b.status == "Booked" for b in self._bookings.values())
        completed = sum(b.status == "Completed" for b in self._bookings.values())
        cancelled = sum(b.status == "Cancelled" for b in self._bookings.values())

        collected = sum(
            (b.total_amount for b in self._bookings.values()
             if b.status == "Completed"),
            Decimal("0.00"),
        )

        print("\n========== BOOKING SUMMARY ==========")
        print(f"Total bookings     : {total}")
        print(f"Active bookings    : {booked}")
        print(f"Completed bookings : {completed}")
        print(f"Cancelled bookings : {cancelled}")
        print(f"Completed value    : Rs. {collected:.2f}")


def add_sample_services(manager):
    """Add a few services so the project can be tried immediately."""
    sample_services = [
        Service("S101", "Home Cleaning", "799.00", 2),
        Service("S102", "AC Servicing", "999.00", 1.5),
        Service("S103", "Plumbing Visit", "499.00", 1),
    ]

    for service in sample_services:
        manager.add_service(service)


def run_demo():
    """Demonstrate the main features without requiring user input."""
    manager = BookingManager()
    add_sample_services(manager)

    manager.show_services()

    manager.book_service(
        "S101",
        "Aarav Sharma",
        "Dharampeth, Nagpur",
        date.today(),
    )

    manager.book_service(
        "S103",
        "Riya Verma",
        "Civil Lines, Nagpur",
        date.today(),
    )

    manager.update_booking_status(1, "Completed")
    manager.show_all_bookings()
    manager.show_summary()


if __name__ == "__main__":
    try:
        run_demo()
    except (ValueError, TypeError) as error:
        print(f"Error: {error}")
