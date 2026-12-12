"""
Home Service Booking System

Manage home services and customer appointments.

Run on Windows:
    py home_service_booking_manager.py
"""

import json
from datetime import datetime


class Service:
    """Store details of a home service."""

    def __init__(self, service_id, name, price, duration):
        if not service_id.strip():
            raise ValueError("Service ID cannot be empty.")
        if not name.strip():
            raise ValueError("Service name cannot be empty.")
        if price <= 0:
            raise ValueError("Price must be greater than zero.")
        if duration <= 0:
            raise ValueError("Duration must be greater than zero.")

        self.service_id = service_id.strip().upper()
        self.name = name.strip().title()
        self.price = float(price)
        self.duration = float(duration)

    def show_details(self):
        print(
            f"{self.service_id:<8} {self.name:<20} "
            f"Rs. {self.price:>8.2f}   {self.duration:g} hour(s)"
        )


class Booking:
    """Store details of one customer booking."""

    def __init__(
        self, booking_id, customer_name, phone, address,
        service, booking_date, time_slot, booked_price=None
    ):
        customer_name = customer_name.strip()
        phone = phone.strip()
        address = address.strip()

        if not customer_name:
            raise ValueError("Customer name cannot be empty.")
        if not phone.isdigit() or len(phone) != 10:
            raise ValueError("Enter a valid 10-digit mobile number.")
        if not address:
            raise ValueError("Address cannot be empty.")

        self.booking_id = booking_id
        self.customer_name = customer_name.title()
        self.phone = phone
        self.address = address
        self.service = service
        self.booking_date = booking_date
        self.time_slot = time_slot

        # Keep the booking price fixed, even if the service price changes later.
        self.price = float(service.price if booked_price is None else booked_price)

        self.status = "Booked"
        self.payment_status = "Pending"

    def show_details(self):
        print("-" * 55)
        print(f"Booking ID     : {self.booking_id}")
        print(f"Customer Name  : {self.customer_name}")
        print(f"Mobile Number  : {self.phone}")
        print(f"Address        : {self.address}")
        print(f"Service        : {self.service.name}")
        print(f"Booking Date   : {self.booking_date}")
        print(f"Time Slot      : {self.time_slot}")
        print(f"Booking Amount : Rs. {self.price:.2f}")
        print(f"Booking Status : {self.status}")
        print(f"Payment Status : {self.payment_status}")


class BookingManager:
    """Add services and manage customer bookings."""

    TIME_SLOTS = {
        "1": "09:00 AM",
        "2": "12:00 PM",
        "3": "03:00 PM",
        "4": "06:00 PM"
    }

    def __init__(self):
        self.services = {}
        self.bookings = {}
        self.next_booking_id = 1
        self.file_name = "home_service_records.json"

    def add_service(self, service):
        if service.service_id in self.services:
            print("This service ID already exists.")
            return

        self.services[service.service_id] = service
        self.save_data()
        print("Service added successfully.")

    def show_services(self):
        print("\n================ AVAILABLE SERVICES ================")
        if not self.services:
            print("No services available.")
            return

        print(f"{'ID':<8} {'SERVICE':<20} {'PRICE':<14} DURATION")
        print("-" * 58)
        for service in self.services.values():
            service.show_details()

    def change_service_price(self, service_id, new_price):
        service = self.services.get(service_id.strip().upper())

        if service is None:
            print("Service not found.")
            return
        if new_price <= 0:
            print("Price must be greater than zero.")
            return

        service.price = float(new_price)
        self.save_data()
        print("Service price updated. Old bookings keep their original price.")

    def remove_service(self, service_id):
        service_id = service_id.strip().upper()

        if service_id not in self.services:
            print("Service not found.")
            return

        for booking in self.bookings.values():
            if booking.service.service_id == service_id:
                print("This service is already used in a booking. It cannot be removed.")
                return

        del self.services[service_id]
        self.save_data()
        print("Service removed successfully.")

    def is_slot_available(self, service_id, booking_date, time_slot, skip_id=None):
        """Check whether a service already has a booking in this time slot."""
        for booking in self.bookings.values():
            if booking.booking_id == skip_id:
                continue

            same_service = booking.service.service_id == service_id
            same_date = booking.booking_date == booking_date
            same_time = booking.time_slot == time_slot
            is_active = booking.status == "Booked"

            if same_service and same_date and same_time and is_active:
                return False

        return True

    def book_service(
        self, service_id, customer_name, phone, address,
        booking_date, time_slot
    ):
        service_id = service_id.strip().upper()
        service = self.services.get(service_id)

        if service is None:
            print("Service ID not found.")
            return

        if not self.is_slot_available(service_id, booking_date, time_slot):
            print("This service is already booked for that date and time.")
            return

        booking = Booking(
            self.next_booking_id,
            customer_name,
            phone,
            address,
            service,
            booking_date,
            time_slot
        )

        self.bookings[self.next_booking_id] = booking
        self.next_booking_id += 1
        self.save_data()

        print("\nBooking completed successfully!")
        booking.show_details()

    def show_all_bookings(self):
        print("\n================ ALL BOOKINGS ================")
        if not self.bookings:
            print("No bookings found.")
            return

        for booking in self.bookings.values():
            booking.show_details()

    def show_bookings_by_status(self, status):
        print(f"\n================ {status.upper()} BOOKINGS ================")
        found = False

        for booking in self.bookings.values():
            if booking.status == status:
                booking.show_details()
                found = True

        if not found:
            print("No bookings found in this status.")

    def search_booking(self, search_value):
        found = False
        search_value = search_value.strip()

        for booking in self.bookings.values():
            if (
                str(booking.booking_id) == search_value
                or booking.phone == search_value
            ):
                booking.show_details()
                found = True

        if not found:
            print("No booking found.")

    def update_booking_date(self, booking_id, new_date, new_time):
        booking = self.bookings.get(booking_id)

        if booking is None:
            print("Booking ID not found.")
            return
        if booking.status != "Booked":
            print("Only active bookings can be rescheduled.")
            return

        if not self.is_slot_available(
            booking.service.service_id,
            new_date,
            new_time,
            skip_id=booking_id
        ):
            print("This service is already booked at that time.")
            return

        booking.booking_date = new_date
        booking.time_slot = new_time
        self.save_data()
        print("Booking date and time updated.")

    def update_booking_status(self, booking_id, new_status):
        booking = self.bookings.get(booking_id)

        if booking is None:
            print("Booking ID not found.")
            return
        if booking.status != "Booked":
            print("This booking is already closed.")
            return
        if new_status not in ("Completed", "Cancelled"):
            print("Choose Completed or Cancelled.")
            return

        booking.status = new_status
        self.save_data()
        print(f"Booking marked as {new_status}.")

    def update_payment(self, booking_id):
        booking = self.bookings.get(booking_id)

        if booking is None:
            print("Booking ID not found.")
            return
        if booking.status == "Cancelled":
            print("Payment cannot be added to a cancelled booking.")
            return
        if booking.payment_status == "Paid":
            print("Payment is already marked as Paid.")
            return

        booking.payment_status = "Paid"
        self.save_data()
        print("Payment marked as Paid.")

    def show_cancelled_bookings(self):
        self.show_bookings_by_status("Cancelled")

    def show_summary(self):
        total = len(self.bookings)
        booked = sum(b.status == "Booked" for b in self.bookings.values())
        completed = sum(b.status == "Completed" for b in self.bookings.values())
        cancelled = sum(b.status == "Cancelled" for b in self.bookings.values())
        paid_amount = sum(
            b.price for b in self.bookings.values()
            if b.payment_status == "Paid"
        )
        pending_amount = sum(
            b.price for b in self.bookings.values()
            if b.payment_status == "Pending" and b.status != "Cancelled"
        )

        print("\n================ BOOKING SUMMARY ================")
        print("Total Bookings      :", total)
        print("Active Bookings     :", booked)
        print("Completed Bookings  :", completed)
        print("Cancelled Bookings  :", cancelled)
        print(f"Paid Amount         : Rs. {paid_amount:.2f}")
        print(f"Pending Amount      : Rs. {pending_amount:.2f}")

    def save_data(self):
        """Save services and bookings in a JSON file."""
        data = {
            "next_booking_id": self.next_booking_id,
            "services": [],
            "bookings": []
        }

        for service in self.services.values():
            data["services"].append({
                "service_id": service.service_id,
                "name": service.name,
                "price": service.price,
                "duration": service.duration
            })

        for booking in self.bookings.values():
            data["bookings"].append({
                "booking_id": booking.booking_id,
                "customer_name": booking.customer_name,
                "phone": booking.phone,
                "address": booking.address,
                "service_id": booking.service.service_id,
                "booking_date": booking.booking_date,
                "time_slot": booking.time_slot,
                "price": booking.price,
                "status": booking.status,
                "payment_status": booking.payment_status
            })

        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        """Load saved services and bookings when the program starts."""
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data.get("services", []):
                service = Service(
                    item["service_id"],
                    item["name"],
                    item["price"],
                    item["duration"]
                )
                self.services[service.service_id] = service

            for item in data.get("bookings", []):
                service = self.services.get(item["service_id"])
                if service is None:
                    continue

                booking = Booking(
                    item["booking_id"],
                    item["customer_name"],
                    item["phone"],
                    item["address"],
                    service,
                    item["booking_date"],
                    item["time_slot"],
                    item.get("price", service.price)
                )
                booking.status = item.get("status", "Booked")
                booking.payment_status = item.get("payment_status", "Pending")
                self.bookings[booking.booking_id] = booking

            saved_next_id = data.get("next_booking_id", 1)
            highest_id = max(self.bookings.keys(), default=0)
            self.next_booking_id = max(saved_next_id, highest_id + 1)
            print("Saved records loaded successfully.")

        except FileNotFoundError:
            print("No old records found. Starting a new booking list.")
        except (KeyError, ValueError, TypeError, json.JSONDecodeError):
            print("Saved file has a problem. Starting with an empty booking list.")
            self.services.clear()
            self.bookings.clear()
            self.next_booking_id = 1


def get_positive_number(message):
    """Read a number greater than zero."""
    while True:
        try:
            number = float(input(message))
            if number <= 0:
                print("Please enter a number greater than zero.")
                continue
            return number
        except ValueError:
            print("Please enter a valid number.")


def get_booking_id():
    """Read a booking ID."""
    while True:
        try:
            booking_id = int(input("Enter booking ID: "))
            if booking_id <= 0:
                print("Booking ID must be greater than zero.")
                continue
            return booking_id
        except ValueError:
            print("Please enter a valid booking ID.")


def get_date():
    """Read a date in DD-MM-YYYY format."""
    while True:
        value = input("Enter date (DD-MM-YYYY): ").strip()

        try:
            selected_date = datetime.strptime(value, "%d-%m-%Y").date()
            if selected_date < datetime.today().date():
                print("Please enter today or a future date.")
                continue
            return selected_date.strftime("%d-%m-%Y")
        except ValueError:
            print("Invalid date. Example: 20-12-2026")


def get_time():
    """Let the user choose a time slot."""
    print("\nChoose a time slot:")
    print("1. 09:00 AM")
    print("2. 12:00 PM")
    print("3. 03:00 PM")
    print("4. 06:00 PM")

    while True:
        choice = input("Enter choice (1-4): ").strip()
        if choice in BookingManager.TIME_SLOTS:
            return BookingManager.TIME_SLOTS[choice]
        print("Please choose a number from 1 to 4.")


def show_menu():
    print("\n============== HOME SERVICE BOOKING ==============")
    print("1.  Show Services")
    print("2.  Add New Service")
    print("3.  Change Service Price")
    print("4.  Remove Service")
    print("5.  Book a Service")
    print("6.  Show All Bookings")
    print("7.  Search Booking")
    print("8.  Change Booking Date and Time")
    print("9.  Complete Booking")
    print("10. Cancel Booking")
    print("11. Mark Payment as Paid")
    print("12. Booking Summary")
    print("13. Show Active Bookings")
    print("14. Show Completed Bookings")
    print("15. Show Cancelled Bookings")
    print("16. Exit")


def add_default_services(manager):
    """Add sample services when the service list is empty."""
    default_services = [
        Service("S101", "Home Cleaning", 799, 2),
        Service("S102", "AC Servicing", 999, 1.5),
        Service("S103", "Plumbing", 499, 1),
        Service("S104", "Electrician", 599, 1),
        Service("S105", "Painting", 1499, 3)
    ]

    for service in default_services:
        manager.add_service(service)


def run_program():
    manager = BookingManager()
    manager.load_data()

    if not manager.services:
        add_default_services(manager)

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                manager.show_services()

            elif choice == "2":
                service_id = input("Enter service ID: ")
                name = input("Enter service name: ")
                price = get_positive_number("Enter service price: Rs. ")
                duration = get_positive_number("Enter duration in hours: ")
                manager.add_service(Service(service_id, name, price, duration))

            elif choice == "3":
                service_id = input("Enter service ID: ")
                price = get_positive_number("Enter new price: Rs. ")
                manager.change_service_price(service_id, price)

            elif choice == "4":
                service_id = input("Enter service ID to remove: ")
                manager.remove_service(service_id)

            elif choice == "5":
                manager.show_services()
                service_id = input("Enter service ID: ")
                name = input("Enter customer name: ")
                phone = input("Enter 10-digit mobile number: ")
                address = input("Enter full address: ")
                booking_date = get_date()
                time_slot = get_time()

                manager.book_service(
                    service_id, name, phone, address, booking_date, time_slot
                )

            elif choice == "6":
                manager.show_all_bookings()

            elif choice == "7":
                search_value = input("Enter booking ID or mobile number: ")
                manager.search_booking(search_value)

            elif choice == "8":
                booking_id = get_booking_id()
                new_date = get_date()
                new_time = get_time()
                manager.update_booking_date(booking_id, new_date, new_time)

            elif choice == "9":
                manager.update_booking_status(get_booking_id(), "Completed")

            elif choice == "10":
                manager.update_booking_status(get_booking_id(), "Cancelled")

            elif choice == "11":
                manager.update_payment(get_booking_id())

            elif choice == "12":
                manager.show_summary()

            elif choice == "13":
                manager.show_bookings_by_status("Booked")

            elif choice == "14":
                manager.show_bookings_by_status("Completed")

            elif choice == "15":
                manager.show_cancelled_bookings()

            elif choice == "16":
                print("Thank you for using Home Service Booking.")
                break

            else:
                print("Please enter a number from 1 to 16.")

        except (ValueError, OSError) as error:
            print("Please check your input or saved file:", error)


if __name__ == "__main__":
    run_program()
