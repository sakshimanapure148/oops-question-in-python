"""Pet Care Appointment Manager

Manage pet details, clinic appointments, cancellations and rescheduling.
This project uses Python OOP concepts and only the standard library.
"""

from datetime import date


class Pet:
    """Store basic information about a pet and its owner."""

    def __init__(self, name, pet_type, owner_name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Pet name cannot be empty.")
        if not isinstance(pet_type, str) or not pet_type.strip():
            raise ValueError("Pet type cannot be empty.")
        if not isinstance(owner_name, str) or not owner_name.strip():
            raise ValueError("Owner name cannot be empty.")

        self.name = name.strip()
        self.pet_type = pet_type.strip()
        self.owner_name = owner_name.strip()

    def matches(self, other_pet):
        """Check whether two pet records describe the same pet."""
        return (
            isinstance(other_pet, Pet)
            and self.name.casefold() == other_pet.name.casefold()
            and self.pet_type.casefold() == other_pet.pet_type.casefold()
            and self.owner_name.casefold() == other_pet.owner_name.casefold()
        )


class Appointment:
    """Represent one pet-care appointment."""

    next_id = 1

    def __init__(self, pet, service, appointment_date, fee):
        if not isinstance(pet, Pet):
            raise TypeError("Appointment must be linked to a Pet object.")
        if not isinstance(service, str) or not service.strip():
            raise ValueError("Service name cannot be empty.")
        if isinstance(fee, bool) or not isinstance(fee, (int, float)) or fee <= 0:
            raise ValueError("Fee must be a positive number.")

        self.appointment_id = Appointment.next_id
        Appointment.next_id += 1
        self.pet = pet
        self.service = service.strip()
        self.appointment_date = self.validate_date(appointment_date)
        self.fee = float(fee)
        self.status = "Booked"

    @staticmethod
    def validate_date(value):
        """Return a valid date string in YYYY-MM-DD format."""
        if not isinstance(value, str):
            raise ValueError("Date must use YYYY-MM-DD format.")

        try:
            parsed_date = date.fromisoformat(value)
        except ValueError:
            raise ValueError("Enter a valid date in YYYY-MM-DD format.")

        if parsed_date.isoformat() != value:
            raise ValueError("Date must use YYYY-MM-DD format.")

        return value

    def cancel(self):
        if self.status == "Cancelled":
            return "This appointment is already cancelled."

        self.status = "Cancelled"
        return "Appointment cancelled successfully."

    def display_details(self):
        print(f"Appointment ID : {self.appointment_id}")
        print(f"Pet            : {self.pet.name} ({self.pet.pet_type})")
        print(f"Owner          : {self.pet.owner_name}")
        print(f"Service        : {self.service}")
        print(f"Date           : {self.appointment_date}")
        print(f"Fee            : Rs. {self.fee:.2f}")
        print(f"Status         : {self.status}")


class PetCareManager:
    """Handle appointment booking and clinic records."""

    def __init__(self, clinic_name):
        if not isinstance(clinic_name, str) or not clinic_name.strip():
            raise ValueError("Clinic name cannot be empty.")

        self.clinic_name = clinic_name.strip()
        self.appointments = []

    def _has_conflict(self, pet, appointment_date, exclude_id=None):
        """Check for another active appointment for the same pet and date."""
        for saved in self.appointments:
            if (
                saved.appointment_id != exclude_id
                and saved.pet.matches(pet)
                and saved.appointment_date == appointment_date
                and saved.status == "Booked"
            ):
                return True
        return False

    def book_appointment(self, pet, service, appointment_date, fee):
        if not isinstance(pet, Pet):
            raise TypeError("Please provide a valid Pet object.")

        valid_date = Appointment.validate_date(appointment_date)

        # Check before creating the appointment so IDs stay in sequence.
        if self._has_conflict(pet, valid_date):
            raise ValueError("This pet already has a booking on that date.")

        appointment = Appointment(pet, service, valid_date, fee)
        self.appointments.append(appointment)
        return appointment

    def find_appointment(self, appointment_id):
        for appointment in self.appointments:
            if appointment.appointment_id == appointment_id:
                return appointment
        return None

    def find_by_owner(self, owner_name):
        if not isinstance(owner_name, str) or not owner_name.strip():
            raise ValueError("Enter an owner name to search.")

        return [
            appointment
            for appointment in self.appointments
            if appointment.pet.owner_name.casefold() == owner_name.strip().casefold()
        ]

    def cancel_appointment(self, appointment_id):
        appointment = self.find_appointment(appointment_id)
        if appointment is None:
            return "Appointment not found."
        return appointment.cancel()

    def reschedule_appointment(self, appointment_id, new_date):
        appointment = self.find_appointment(appointment_id)

        if appointment is None:
            return "Appointment not found."
        if appointment.status == "Cancelled":
            return "A cancelled appointment cannot be rescheduled."

        valid_date = Appointment.validate_date(new_date)
        if self._has_conflict(
            appointment.pet, valid_date, exclude_id=appointment_id
        ):
            return "This pet already has another appointment on that date."

        appointment.appointment_date = valid_date
        return "Appointment rescheduled successfully."

    def show_all_appointments(self):
        if not self.appointments:
            print("No appointments found.")
            return

        print(f"\n--- {self.clinic_name}: Appointment List ---")
        for appointment in self.appointments:
            appointment.display_details()
            print("-" * 38)

    def total_booked_fees(self):
        return sum(
            appointment.fee
            for appointment in self.appointments
            if appointment.status == "Booked"
        )

    def show_summary(self):
        total = len(self.appointments)
        active = sum(a.status == "Booked" for a in self.appointments)
        cancelled = total - active

        print(f"\n--- {self.clinic_name}: Summary ---")
        print(f"Total appointments : {total}")
        print(f"Active bookings    : {active}")
        print(f"Cancelled bookings: {cancelled}")
        print(f"Active fees        : Rs. {self.total_booked_fees():.2f}")


def main():
    clinic = PetCareManager("Happy Paws Pet Clinic")

    bruno = Pet("Bruno", "Dog", "Aarav")
    milo = Pet("Milo", "Cat", "Riya")

    first = clinic.book_appointment(bruno, "Grooming", "2026-12-12", 700)
    second = clinic.book_appointment(milo, "Health Check-up", "2026-12-13", 500)

    print("Appointment booked:")
    first.display_details()

    print("\nSearching by appointment ID:")
    found = clinic.find_appointment(second.appointment_id)
    if found:
        found.display_details()

    print("\nSearching appointments for owner Riya:")
    for appointment in clinic.find_by_owner("Riya"):
        appointment.display_details()

    print("\nRescheduling Milo's appointment:")
    print(clinic.reschedule_appointment(second.appointment_id, "2026-12-14"))

    print("\nCancelling Bruno's appointment:")
    print(clinic.cancel_appointment(first.appointment_id))

    clinic.show_all_appointments()
    clinic.show_summary()


if __name__ == "__main__":
    main()
