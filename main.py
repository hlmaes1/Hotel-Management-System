import datetime
import random

# ------------------------------
# Data Models
# ------------------------------

class Guest:
    """
    Represents a hotel guest.
    
    Attributes:
        name (str): Guest's full name
        phone (str): Guest's phone number
        email (str): Guest's email
        history (list): List of past Reservation objects
        preferences (dict): Guest preferences, e.g., preferred room type and notes
    """
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email
        self.history = []  # Past reservations
        self.preferences = {"room_type": None, "notes": ""}

    def add_reservation_history(self, reservation):
        """
        Add a reservation to the guest's history.
        """
        self.history.append(reservation)

    def update_preferences(self, room_type=None, notes=None):
        """
        Update guest preferences for future stays.
        """
        if room_type:
            self.preferences["room_type"] = room_type
        if notes:
            self.preferences["notes"] = notes

    def total_spent(self):
        """
        Calculate total amount spent by guest on paid reservations.
        """
        return sum(r.total_cost() for r in self.history if r.paid)

    def total_nights(self):
        """
        Calculate total nights stayed by guest across past reservations.
        """
        return sum(r.days for r in self.history)


class Room:
    """
    Represents a hotel room.
    
    Attributes:
        number (int): Room number
        room_type (str): Room type (Single, Double, Penthouse)
        price (float): Price per night
        status (str): Room status (available, booked, occupied, cleaning)
    """
    def __init__(self, number, room_type, price):
        self.number = number
        self.room_type = room_type
        self.price = price
        self.status = "available"

    def __str__(self):
        return f"Room {self.number} | {self.room_type} | ${self.price:.2f}/night | {self.status}"


class Reservation:
    """
    Represents a hotel reservation.
    
    Attributes:
        guest (Guest): Guest who made the reservation
        room (Room): Room reserved
        checkin (date): Check-in date
        checkout (date): Check-out date
        days (int): Number of nights
        id (int): Unique reservation ID
        restaurant_charges (float): Extra charges
        paid (bool): Whether reservation is paid
        checked_in (bool): Whether guest has checked in
        checked_out (bool): Whether guest has checked out
    """
    def __init__(self, guest, room, checkin, checkout):
        self.guest = guest
        self.room = room
        self.checkin = checkin
        self.checkout = checkout
        self.days = (checkout - checkin).days
        self.id = random.randint(1000, 9999)
        self.restaurant_charges = 0
        self.paid = False
        self.checked_in = False
        self.checked_out = False

    def total_cost(self):
        """
        Calculate total cost of reservation including:
        - Base room cost
        - Seasonal surcharges (e.g., holidays: +20%)
        - Discounts for long stays (e.g., >5 nights: -10%)
        - Restaurant charges
        """
        base_cost = self.room.price * self.days
        
        # Seasonal surcharge for holidays: Dec 20 - Dec 31
        seasonal_surcharge = 0
        holiday_start = datetime.date(self.checkin.year, 12, 20)
        holiday_end = datetime.date(self.checkin.year, 12, 31)
        for day_offset in range(self.days):
            day = self.checkin + datetime.timedelta(days=day_offset)
            if holiday_start <= day <= holiday_end:
                seasonal_surcharge += self.room.price * 0.2

        # Discount for long stays (>5 nights)
        discount = 0
        if self.days > 5:
            discount = (base_cost + seasonal_surcharge) * 0.10

        total = base_cost + seasonal_surcharge - discount + self.restaurant_charges
        return round(total, 2)


class HousekeepingTask:
    """
    Represents a housekeeping task for a room.
    
    Attributes:
        room (Room): Room assigned to housekeeping
        assigned_to (str): Staff name
        status (str): Task status (scheduled, in-progress, completed)
    """
    def __init__(self, room, assigned_to=None):
        self.room = room
        self.assigned_to = assigned_to
        self.status = "scheduled"

    def mark_in_progress(self):
        self.status = "in-progress"

    def mark_completed(self):
        """
        Mark task completed and update room to available.
        """
        self.status = "completed"
        self.room.status = "available"


# ------------------------------
# Hotel Management System
# ------------------------------

class Hotel:
    """
    Main hotel management system class.
    
    Attributes:
        rooms (list): List of Room objects
        guests (list): List of Guest objects
        reservations (list): List of Reservation objects
        housekeeping_tasks (list): List of HousekeepingTask objects
    """
    def __init__(self):
        self.rooms = []
        self.guests = []
        self.reservations = []
        self.housekeeping_tasks = []
        self.create_rooms()

    def create_rooms(self):
        """
        Initialize rooms for the hotel.
        """
        for n in range(301, 306):
            self.rooms.append(Room(n, "Single", 80.0))
        for n in range(401, 406):
            self.rooms.append(Room(n, "Double", 120.0))
        for n in range(501, 503):
            self.rooms.append(Room(n, "Penthouse", 350.0))

    @staticmethod
    def parse_date(date_str):
        """
        Parse string to datetime.date object.
        """
        return datetime.datetime.strptime(date_str, "%m/%d/%Y").date()

    def room_available(self, room, start, end):
        """
        Check if a room is available for a given date range.
        Prevents booking conflicts.
        """
        for r in self.reservations:
            if r.room == room:
                # Overlapping date check
                if not (end <= r.checkin or start >= r.checkout):
                    return False
        return room.status in ["available", "cleaning"]

    def get_reservation_by_id(self, rid):
        """
        Retrieve a reservation by ID.
        """
        for r in self.reservations:
            if r.id == rid:
                return r
        return None

    # --------------------------
    # Guest Management
    # --------------------------

    def register_guest(self):
        """
        Register a new guest in the system.
        """
        print("\n--- REGISTER GUEST ---")
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        g = Guest(name, phone, email)
        self.guests.append(g)
        print(f"Guest {name} registered successfully.")

    # --------------------------
    # Reservation Management
    # --------------------------

    def make_reservation(self):
        """
        Create a reservation for a single room.
        """
        print("\n--- NEW RESERVATION ---")
        guest_name = input("Guest name: ")
        guest = next((g for g in self.guests if g.name == guest_name), None)
        if not guest:
            print("Guest not found. Please register first.")
            return

        room_num = int(input("Room number: "))
        room = next((r for r in self.rooms if r.number == room_num), None)
        if not room:
            print("Room not found.")
            return

        start = self.parse_date(input("Check-in (MM/DD/YYYY): "))
        end = self.parse_date(input("Check-out (MM/DD/YYYY): "))
        if start >= end:
            print("Invalid date range.")
            return

        if not self.room_available(room, start, end):
            print("Room is NOT available for these dates.")
            return

        res = Reservation(guest, room, start, end)
        self.reservations.append(res)
        room.status = "booked"
        guest.update_preferences(room_type=room.room_type)
        print(f"Reservation created: ID {res.id} for Room {room.number}")

    def make_multi_reservation(self):
        """
        Create reservations for multiple rooms in a single transaction.
        """
        print("\n--- NEW MULTI-ROOM RESERVATION ---")
        guest_name = input("Guest name: ")
        guest = next((g for g in self.guests if g.name == guest_name), None)
        if not guest:
            print("Guest not found. Please register first.")
            return

        start = self.parse_date(input("Check-in (MM/DD/YYYY): "))
        end = self.parse_date(input("Check-out (MM/DD/YYYY): "))
        if start >= end:
            print("Invalid date range.")
            return

        room_nums = input("Enter room numbers separated by commas (e.g., 301,302): ")
        room_nums = [int(r.strip()) for r in room_nums.split(",")]

        created_reservations = []

        for room_num in room_nums:
            room = next((r for r in self.rooms if r.number == room_num), None)
            if not room:
                print(f"Room {room_num} not found. Skipping.")
                continue
            if not self.room_available(room, start, end):
                print(f"Room {room.number} is NOT available. Skipping.")
                continue

            res = Reservation(guest, room, start, end)
            self.reservations.append(res)
            room.status = "booked"
            guest.update_preferences(room_type=room.room_type)
            created_reservations.append(res)
            print(f"Reservation created: ID {res.id} for Room {room.number}")

        if not created_reservations:
            print("No reservations could be created.")
        else:
            print(f"\nSuccessfully booked {len(created_reservations)} room(s) for {guest.name}.")

    # --------------------------
    # Room Viewing and Search
    # --------------------------

    def view_rooms(self):
        """
        Display all rooms with current status.
        """
        print("\n--- ROOMS ---")
        today = datetime.date.today()
        for r in self.rooms:
            display_status = r.status
            # Check for future reservations
            for res in self.reservations:
                if res.room == r and not res.checked_in and not res.checked_out:
                    if res.checkin > today:
                        display_status = "booked"
                        break
            print(f"Room {r.number} | {r.room_type} | ${r.price:.2f}/night | {display_status}")

    def search_rooms_by_type(self):
        """
        Search and display rooms by type.
        """
        room_type = input("Enter room type to search (Single/Double/Penthouse): ").strip().lower()
        print(f"\n--- ROOMS OF TYPE '{room_type.capitalize()}' ---")
        found = False
        for r in self.rooms:
            if r.room_type.lower() == room_type:
                print(r)
                found = True
        if not found:
            print("No rooms found for this type.")

    def filter_rooms_by_price(self):
        """
        Filter rooms within a price range.
        """
        min_price = float(input("Enter minimum price: "))
        max_price = float(input("Enter maximum price: "))
        print(f"\n--- ROOMS BETWEEN ${min_price:.2f} and ${max_price:.2f} ---")
        found = False
        for r in self.rooms:
            if min_price <= r.price <= max_price:
                print(r)
                found = True
        if not found:
            print("No rooms found in this price range.")

    def find_available_rooms_by_date(self):
        """
        Display rooms available for a specific date range.
        """
        start = self.parse_date(input("Enter start date (MM/DD/YYYY): "))
        end = self.parse_date(input("Enter end date (MM/DD/YYYY): "))
        print(f"\n--- AVAILABLE ROOMS FROM {start} TO {end} ---")
        found = False
        for r in self.rooms:
            if self.room_available(r, start, end):
                print(r)
                found = True
        if not found:
            print("No rooms available for these dates.")

    # --------------------------
    # Check-in / Check-out
    # --------------------------

    def check_in(self):
        """
        Check in a guest for a reservation.
        """
        print("\n--- CHECK-IN ---")
        rid = int(input("Reservation ID: "))
        res = self.get_reservation_by_id(rid)
        if not res:
            print("Reservation not found.")
            return
        if res.checked_in:
            print("Already checked in.")
            return
        res.checked_in = True
        res.room.status = "occupied"
        print(f"Guest {res.guest.name} checked in to Room {res.room.number}.")

    def check_out(self):
        """
        Check out a guest, update room status to cleaning, and schedule housekeeping.
        """
        print("\n--- CHECK-OUT ---")
        rid = int(input("Reservation ID: "))
        res = self.get_reservation_by_id(rid)
        if not res:
            print("Reservation not found.")
            return
        if res.checked_out:
            print("Already checked out.")
            return
        res.checked_out = True
        res.checked_in = False
        res.room.status = "cleaning"
        print(f"Guest {res.guest.name} checked out. Room {res.room.number} set to cleaning.")

        # Add reservation to guest history
        res.guest.add_reservation_history(res)

        # Schedule housekeeping
        task = HousekeepingTask(res.room)
        self.housekeeping_tasks.append(task)
        print(f"Housekeeping scheduled for Room {res.room.number}.")

    def finish_cleaning(self):
        """
        Mark a room as cleaned and available.
        """
        print("\n--- FINISH CLEANING ---")
        rid = int(input("Reservation ID: "))
        res = self.get_reservation_by_id(rid)
        if not res:
            print("Reservation not found.")
            return
        res.room.status = "available"
        for task in self.housekeeping_tasks:
            if task.room == res.room:
                task.mark_completed()
        print(f"Room {res.room.number} is now available.")

    # --------------------------
    # Payments
    # --------------------------

    def add_restaurant_charge(self):
        """
        Add restaurant charges to a reservation.
        """
        print("\n--- ADD RESTAURANT CHARGE ---")
        rid = int(input("Reservation ID: "))
        res = self.get_reservation_by_id(rid)
        if not res or res.checked_out:
            print("Invalid reservation ID.")
            return
        charge = float(input("Enter amount: $"))
        res.restaurant_charges += charge
        print(f"${charge:.2f} added to reservation {res.id}.")

    def process_payment(self):
        """
        Process payment for a reservation.
        """
        print("\n--- PAYMENT / BILLING ---")
        rid = int(input("Reservation ID: "))
        res = self.get_reservation_by_id(rid)
        if not res:
            print("Reservation not found.")
            return
        if res.paid:
            print("Already paid.")
            return
        total = res.total_cost()
        print(f"Total Amount Due: ${total:.2f}")
        method = input("Payment method (Card/Cash/Other): ")
        confirm = input("Confirm payment? (y/n): ")
        if confirm.lower() == "y":
            res.paid = True
            if res.checked_out:
                res.room.status = "cleaning"
            print("Payment complete. Receipt generated.")
        else:
            print("Payment canceled.")

    # --------------------------
    # Guest History / Preferences
    # --------------------------

    def view_guest_history(self):
        """
        Display guest reservation history and preferences.
        """
        print("\n--- GUEST HISTORY / PREFERENCES ---")
        guest_name = input("Guest name: ")
        guest = next((g for g in self.guests if g.name == guest_name), None)
        if not guest:
            print("Guest not found.")
            return
        print(f"\n--- HISTORY FOR {guest.name} ---")
        if not guest.history:
            print("No past reservations.")
        else:
            for r in guest.history:
                print(f"Room {r.room.number} | {r.room.room_type} | "
                      f"{r.checkin} -> {r.checkout} | Paid: {r.paid} | Total: ${r.total_cost():.2f}")
        print("\n--- PREFERENCES ---")
        print(f"Preferred room type: {guest.preferences['room_type']}")
        print(f"Notes: {guest.preferences['notes']}")

    # --------------------------
    # Housekeeping
    # --------------------------

    def view_housekeeping_schedule(self):
        """
        Display current housekeeping tasks.
        """
        print("\n--- HOUSEKEEPING SCHEDULE ---")
        if not self.housekeeping_tasks:
            print("No tasks scheduled.")
            return
        for idx, task in enumerate(self.housekeeping_tasks, 1):
            assigned = task.assigned_to if task.assigned_to else "Unassigned"
            print(f"{idx}. Room {task.room.number} | Status: {task.status} | Assigned: {assigned}")

    def update_housekeeping_status(self):
        """
        Update a housekeeping task status.
        """
        print("\n--- UPDATE HOUSEKEEPING TASK ---")
        self.view_housekeeping_schedule()
        idx = int(input("Task number to update: ")) - 1
        if idx < 0 or idx >= len(self.housekeeping_tasks):
            print("Invalid task.")
            return
        task = self.housekeeping_tasks[idx]
        print(f"1. Mark In-Progress\n2. Mark Completed")
        choice = input("Select: ")
        if choice == "1":
            task.mark_in_progress()
            print(f"Task for Room {task.room.number} marked in-progress.")
        elif choice == "2":
            task.mark_completed()
            print(f"Task for Room {task.room.number} marked completed. Room now available.")
        else:
            print("Invalid choice.")

    # --------------------------
    # Reporting
    # --------------------------

    def view_reservations(self):
        """
        View all reservations.
        """
        print("\n--- RESERVATIONS ---")
        for r in self.reservations:
            print(f"Res {r.id}: {r.guest.name} | Room {r.room.number} | "
                  f"{r.checkin} -> {r.checkout} | Paid: {r.paid} | Checked-in: {r.checked_in}")

    def report(self):
        """
        Display hotel report: total revenue and occupancy.
        """
        print("\n--- HOTEL REPORT ---")
        total_revenue = sum(r.total_cost() for r in self.reservations if r.paid)
        occupied = sum(1 for r in self.rooms if r.status == "occupied")
        print(f"Total Revenue: ${total_revenue:.2f}")
        print(f"Occupied Rooms: {occupied}/{len(self.rooms)}")


# ------------------------------
# Example Test Cases
# ------------------------------

def run_test_cases():
    """
    Run example test cases for the hotel system.
    """
    hotel = Hotel()
    
    # Register guests
    guest1 = Guest("Alice Smith", "123-456-7890", "alice@example.com")
    guest2 = Guest("Bob Jones", "987-654-3210", "bob@example.com")
    hotel.guests.extend([guest1, guest2])
    
    # Make reservations
    r1 = Reservation(guest1, hotel.rooms[0], datetime.date(2025, 12, 20), datetime.date(2025, 12, 25))
    r2 = Reservation(guest2, hotel.rooms[1], datetime.date(2025, 12, 22), datetime.date(2025, 12, 24))
    hotel.reservations.extend([r1, r2])
    hotel.rooms[0].status = "booked"
    hotel.rooms[1].status = "booked"
    
    # Test total cost calculation (includes holiday surcharge)
    assert r1.total_cost() > r1.room.price * r1.days, "Holiday surcharge should apply"
    
    # Check availability
    assert not hotel.room_available(hotel.rooms[0], datetime.date(2025, 12, 21), datetime.date(2025, 12, 23)), "Room 301 should not be available"
    assert hotel.room_available(hotel.rooms[2], datetime.date(2025, 12, 21), datetime.date(2025, 12, 23)), "Room 303 should be available"
    
    print("All test cases passed!")


# ------------------------------
# Main Menu
# ------------------------------

def main():
    hotel = Hotel()
    while True:
        print("\n====== FRENCHMEN HOTEL ======")
        print("1. Register Guest")
        print("2. New Reservation")
        print("2a. New Multi-Room Reservation")
        print("3. View Rooms")
        print("3a. Search Rooms by Type")
        print("3b. Filter Rooms by Price")
        print("3c. Find Available Rooms by Date")
        print("4. View Reservations")
        print("5. Add Restaurant Charge")
        print("6. View Guest History / Preferences")
        print("10. Check-in")
        print("11. Check-out")
        print("12. Finish Cleaning")
        print("16. View Housekeeping Schedule")
        print("17. Update Housekeeping Task")
        print("14. Payment / Billing")
        print("15. Report")
        print("99. Run Test Cases")
        print("0. Exit")
        choice = input("Select: ")

        if choice == "1":
            hotel.register_guest()
        elif choice == "2":
            hotel.make_reservation()
        elif choice == "2a":
            hotel.make_multi_reservation()
        elif choice == "3":
            hotel.view_rooms()
        elif choice == "3a":
            hotel.search_rooms_by_type()
        elif choice == "3b":
            hotel.filter_rooms_by_price()
        elif choice == "3c":
            hotel.find_available_rooms_by_date()
        elif choice == "4":
            hotel.view_reservations()
        elif choice == "5":
            hotel.add_restaurant_charge()
        elif choice == "6":
            hotel.view_guest_history()
        elif choice == "10":
            hotel.check_in()
        elif choice == "11":
            hotel.check_out()
        elif choice == "12":
            hotel.finish_cleaning()
        elif choice == "16":
            hotel.view_housekeeping_schedule()
        elif choice == "17":
            hotel.update_housekeeping_status()
        elif choice == "14":
            hotel.process_payment()
        elif choice == "15":
            hotel.report()
        elif choice == "99":
            run_test_cases()
        elif choice == "0":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
