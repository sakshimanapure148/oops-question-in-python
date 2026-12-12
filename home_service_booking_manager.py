"""
Home Service Booking System

This program is used to add services and manage customer bookings.

Run:
    py home_service_booking_manager.py
"""

import json
from datetime import datetime


class Service:
    """Store the details of one service."""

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
        self.duration = duration

    def show_details(self):
        print(
            f"{self.service_id} | {self.name} | "
            f"Rs. {self.price:.2f} | {self.duration} hour(s)"
        )


class Booking:
    """Store the details of one customer booking."""

    def __init__(
        self, booking_id, customer_name, phone, address,
        service, booking_date, time_slot
    ):
        if not customer_name.strip():
            raise ValueError("Customer name cannot be empty.")
        if not phone.isdigit() or len(phone) != 10:
            raise ValueError("Enter a valid 10-digit mobile number.")
        if not address.strip():
            raise ValueError("Address cannot be empty.")

        self.booking_id = booking_id
        self.customer_name = customer_name.strip().title()
        self.phone = phone
        self.address = address.strip()
        self.service = service
        self.booking_date = booking_date
        self.time_slot = time_slot
        self.status = "Booked"
        self.payment_status = "Pending"

    def show_details(self):
        print("-" * 50)
        print("Booking ID    :", self.booking_id)
        print("Customer Name :", self.customer_name)
        print("Mobile Number :", self.phone)
        print("Address       :", self.address)
        print("Service       :", self.service.name)
        print("Date          :", self.booking_date)
        print("Time          :", self.time_slot)
        print(f"Amount        : Rs. {self.service.price:.2f}")
        print("Booking Status:", self.status)
        print("Payment       :", self.payment_status)


class BookingManager:
    """Add services and manage customer bookings."""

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
        print("Service added successfully.")
        self.save_data()

    def show_services(self):
        print("\n========== AVAILABLE SERVICES ==========")
        if not self.services:
            print("No services available.")
            return

        for service in self.services.values():
            service.show_details()

    def change_service_price(self, service_id, new_price):
        service = self.services.get(service_id.upper())

        if service is None:
            print("Service not found.")
            return

        if new_price <= 0:
            print("Price must be greater than zero.")
            return

        service.price = float(new_price)
        print("Service price updated.")
        self.save_data()

    def remove_service(self, service_id):
        service_id = service_id.upper()

        if service_id not in self.services:
            print("Service not found.")
            return

        for booking in self.bookings.values():
            if booking.service.service_id == service_id and booking.status == "Booked":
                print("This service has an active booking. It cannot be removed.")
                return

        del self.services[service_id]
        print("Service removed.")
        self.save_data()

    def book_service(
        self, service_id, customer_name, phone, address,
        booking_date, time_slot
    ):
        service = self.services.get(service_id.upper())

        if service is None:
            print("Service ID not found.")
            return

        for booking in self.bookings.values():
            same_service = booking.service.service_id == service_id.upper()
            same_date = booking.booking_date == booking_date
            same_time = booking.time_slot == time_slot
            if same_service and same_date and same_time and booking.status == "Booked":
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

        print("\nBooking completed successfully!")
        booking.show_details()
        self.save_data()

    def show_all_bookings(self):
        print("\n========== ALL BOOKINGS ==========")
        if not self.bookings:
            print("No bookings found.")
            return

        for booking in self.bookings.values():
            booking.show_details()

    def search_booking(self, search_value):
        found = False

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
            print("Only booked appointments can be changed.")
            return

        for other in self.bookings.values():
            if (
                other.booking_id != booking_id
                and other.service.service_id == booking.service.service_id
                and other.booking_date == new_date
                and other.time_slot == new_time
                and other.status == "Booked"
            ):
                print("This service is already booked at that time.")
                return

        booking.booking_date = new_date
        booking.time_slot = new_time
        print("Booking date and time updated.")
        self.save_data()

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
        print("Booking status updated.")
        self.save_data()

    def update_payment(self, booking_id):
        booking = self.bookings.get(booking_id)

        if booking is None:
            print("Booking ID not found.")
            return

        if booking.status == "Cancelled":
            print("Payment cannot be updated for a cancelled booking.")
            return

        booking.payment_status = "Paid"
        print("Payment marked as Paid.")
        self.save_data()

    def show_summary(self):
        total = len(self.bookings)
        booked = 0
        completed = 0
        cancelled = 0
        paid_amount = 0

        for booking in self.bookings.values():
            if booking.status == "Booked":
                booked += 1
            elif booking.status == "Completed":
                completed += 1
            elif booking.status == "Cancelled":
                cancelled += 1

            if booking.payment_status == "Paid":
                paid_amount += booking.service.price

        print("\n========== BOOKING SUMMARY ==========")
        print("Total Bookings     :", total)
        print("Active Bookings    :", booked)
        print("Completed Bookings :", completed)
        print("Cancelled Bookings :", cancelled)
        print(f"Paid Amount        : Rs. {paid_amount:.2f}")

    def save_data(self):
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
                "status": booking.status,
                "payment_status": booking.payment_status
            })

        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data["services"]:
                service = Service(
                    item["service_id"],
                    item["name"],
                    item["price"],
                    item["duration"]
                )
                self.services[service.service_id] = service

            for item in data["bookings"]:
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
                    item["time_slot"]
                )
                booking.status = item["status"]
                booking.payment_status = item["payment_status"]
                self.bookings[booking.booking_id] = booking

            self.next_booking_id = data["next_booking_id"]
            print("Old records loaded.")
        except FileNotFoundError:
            print("New record file created when you save your first change.")
        except (KeyError, ValueError, TypeError, json.JSONDecodeError):
            print("Saved records could not be read. Starting with an empty list.")


def get_date():
    """Ask for a date in day-month-year format."""
    while True:
        value = input("Enter date (DD-MM-YYYY): ")
        try:
            selected_date = datetime.strptime(value, "%d-%m-%Y").date()
            if selected_date < datetime.today().date():
                print("Please enter today or a future date.")
                continue
            return selected_date.strftime("%d-%m-%Y")
        except ValueError:
            print("Date format is not correct. Example: 20-12-2026")


def get_time():
    """Ask for a time slot."""
    print("1. 09:00 AM")
    print("2. 12:00 PM")
    print("3. 03:00 PM")
    print("4. 06:00 PM")

    choices = {
        "1": "09:00 AM",
        "2": "12:00 PM",
        "3": "03:00 PM",
        "4": "06:00 PM"
    }

    while True:
        choice = input("Choose time: ")
        if choice in choices:
            return choices[choice]
        print("Please choose from 1 to 4.")


def show_menu():
    print("\n========== HOME SERVICE BOOKING ==========")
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
    print("13. Exit")


def run_program():
    manager = BookingManager()
    manager.load_data()

    if not manager.services:
        manager.add_service(Service("S101", "Home Cleaning", 799, 2))
        manager.add_service(Service("S102", "AC Servicing", 999, 1.5))
        manager.add_service(Service("S103", "Plumbing", 499, 1))
        manager.add_service(Service("S104", "Electrician", 599, 1))
        manager.add_service(Service("S105", "Painting", 1499, 3))

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                manager.show_services()

            elif choice == "2":
                service_id = input("Enter service ID: ")
                name = input("Enter service name: ")
                price = float(input("Enter service price: Rs. "))
                duration = float(input("Enter duration in hours: "))
                manager.add_service(Service(service_id, name, price, duration))

            elif choice == "3":
                service_id = input("Enter service ID: ")
                price = float(input("Enter new price: Rs. "))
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
                booking_id = int(input("Enter booking ID: "))
                new_date = get_date()
                new_time = get_time()
                manager.update_booking_date(booking_id, new_date, new_time)

            elif choice == "9":
                booking_id = int(input("Enter booking ID: "))
                manager.update_booking_status(booking_id, "Completed")

            elif choice == "10":
                booking_id = int(input("Enter booking ID: "))
                manager.update_booking_status(booking_id, "Cancelled")

            elif choice == "11":
                booking_id = int(input("Enter booking ID: "))
                manager.update_payment(booking_id)

            elif choice == "12":
                manager.show_summary()

            elif choice == "13":
                print("Thank you for using Home Service Booking.")
                break

            else:
                print("Please enter a number from 1 to 13.")

        except ValueError as error:
            print("Please check your input:", error)


if __name__ == "__main__":
    run_program()
