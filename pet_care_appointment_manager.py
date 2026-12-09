"""Pet Care Appointment Manager

A small OOP project for booking and managing pet-care appointments.
"""


class Pet:
    def __init__(self, name, pet_type, owner_name):
        if not name.strip():
            raise ValueError("Pet name cannot be empty.")
        if not pet_type.strip():
            raise ValueError("Pet type cannot be empty.")
        if not owner_name.strip():
            raise ValueError("Owner name cannot be empty.")

        self.name = name.strip()
        self.pet_type = pet_type.strip()
        self.owner_name = owner_name.strip()


class Appointment:
    next_id = 1

    def __init__(self, pet, service, appointment_date, fee):
        if not isinstance(pet, Pet):
            raise TypeError("Appointment must be linked to a Pet object.")
        if not service.strip():
            raise ValueError("Service name cannot be empty.")
        if fee <= 0:
            raise ValueError("Fee must be greater than zero.")

        # Check that the date is written in YYYY-MM-DD format.
        from datetime import date
        try:
            date.fromisoformat(appointment_date)
        except ValueError:
            raise ValueError("Date must be valid and use YYYY-MM-DD format.")

        self.appointment_id = Appointment.next_id
        Appointment.next_id += 1
        self.pet = pet
        self.service = service.strip()
        self.appointment_date = appointment_date
        self.fee = fee
        self.status = "Booked"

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
    def __init__(self, clinic_name):
        if not clinic_name.strip():
            raise ValueError("Clinic name cannot be empty.")

        self.clinic_name = clinic_name.strip()
        self.appointments = []

    def book_appointment(self, pet, service, appointment_date, fee):
        appointment = Appointment(pet, service, appointment_date, fee)

        # Avoid booking the same pet for two active appointments on one date.
        for saved in self.appointments:
            same_pet = saved.pet.name.lower() == pet.name.lower()
            same_date = saved.appointment_date == appointment_date
            if same_pet and same_date and saved.status == "Booked":
                raise ValueError("This pet already has a booking on that date.")

        self.appointments.append(appointment)
        return appointment

    def find_appointment(self, appointment_id):
        for appointment in self.appointments:
            if appointment.appointment_id == appointment_id:
                return appointment
        return None

    def show_all_appointments(self):
        if not self.appointments:
            print("No appointments found.")
            return

        print(f"\n--- {self.clinic_name}: Appointment List ---")
        for appointment in self.appointments:
            appointment.display_details()
            print("-" * 35)

    def total_booked_fees(self):
        return sum(
            appointment.fee
            for appointment in self.appointments
            if appointment.status == "Booked"
        )


def main():
    clinic = PetCareManager("Happy Paws Pet Clinic")

    pet1 = Pet("Bruno", "Dog", "Aarav")
    pet2 = Pet("Milo", "Cat", "Riya")

    first = clinic.book_appointment(pet1, "Grooming", "2026-12-12", 700)
    clinic.book_appointment(pet2, "Health Check-up", "2026-12-13", 500)

    print("First appointment created:")
    first.display_details()

    print("\nSearching for appointment ID 2:")
    found = clinic.find_appointment(2)
    if found:
        found.display_details()
    else:
        print("Appointment not found.")

    print("\n" + first.cancel())
    clinic.show_all_appointments()
    print(f"Total fees from active bookings: Rs. {clinic.total_booked_fees():.2f}")


if __name__ == "__main__":
    main()
