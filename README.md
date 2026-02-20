Frenchmen Hotel Management System
Overview

The Frenchmen Hotel Management System is a Python-based console application
that allows hotel staff to manage guest registration, room inventory,
reservations, payments, check-ins/check-outs, housekeeping, and reporting.
It is designed using object-oriented programming for clarity, modularity,
and maintainability.

I. Core Functionality

1. Room Inventory Management: Track rooms by type (Single, Double, Penthouse),
status (available, booked, occupied, cleaning), and pricing.

2. Guest Registration: Register new guests with contact information and
preferences.

3. Reservation System: Single and multi-room reservations. Validates date
ranges and prevents booking conflicts.
Calculates total cost with seasonal surcharges and long-stay discounts.

4. Check-in / Check-out: Update room statuses and manage housekeeping
scheduling.

5. Payments: Process payments, add restaurant charges, and generate receipts.

6. Search & Filter: Search rooms by type, filter by price, and find
available rooms by date.

7. Guest History & Preferences: Maintain past reservation history and
preferred room type.

8. Housekeeping Management: Track tasks, assign staff, and mark rooms
cleaned.

9. Reporting: View occupancy rates and total revenue.

II. Advanced Features

1. Pricing tiers with seasonal surcharges and long-stay discounts.

2. Multi-room bookings.

3. Booking conflict prevention.

4. Test cases for validating system logic.

III. Installation

1. Requirements:

Python 3.8+ (tested with 3.11)

No external packages required.

2. Download:

Clone the repository:

git clone <repository-url>
cd frenchmen-hotel-system

3. Run the Program:

python hotel_management.py

IV. Usage

Upon running, the system displays a menu with numbered options:

- Register Guests (1)

- New Reservation (2) or Multi-Room Reservation (2a)

- View Rooms (3)

- Search Rooms by Type (3a)

- Filter Rooms by Price (3b)

- Find Available Rooms by Date (3c)

- View Reservations (4)

- Add Restaurant Charges (5)

- Guest History / Preferences (6)

- Check-in (10) / Check-out (11)

- Finish Cleaning (12)

- Housekeeping Schedule (16) / Update Task (17)

- Payment / Billing (14)

- Hotel Report (15)

- Run Example Test Cases (99)

- Exit (0)

The system prompts for input such as guest names, room numbers, dates, \
and payment details.

V. Design Summary
1. Classes:

- Guest: Stores guest details, history, and preferences.

- Room: Tracks room type, status, and pricing.

- Reservation: Handles booking information, calculates total cost, and tracks payment/check-in status.

- HousekeepingTask: Represents cleaning tasks assigned to rooms.

- Hotel: Core class that manages rooms, guests, reservations, payments, housekeeping, and reports.

2. Key Concepts:

- Object-Oriented Design: Each entity (Guest, Room, Reservation) is represented as a class with clear responsibilities.

- Modular Methods: Each functionality (check-in, check-out, payment, search, report) is implemented as a separate method.

- Booking Conflict Prevention: Reservations cannot overlap for the same room.

- Pricing Logic: Seasonal surcharges and discounts applied automatically in Reservation.total_cost().

- Testability: Example test cases validate core functionality such as availability checks and cost calculation.

3. Example Test Cases

- Run via menu option 99:

- Registers two guests.

- Books rooms with overlapping dates and checks conflict prevention.

- Calculates total costs with seasonal pricing.

- Checks availability of rooms.

- Prints "All test cases passed!" if all checks succeed.

VI. Project Structure
frenchmen-hotel-system/
├── hotel_management.py      # Main program with classes and menu
├── README.md                # Project documentation
└── .gitignore               # Ignore Python cache files

VII. Known Limitations

- Console-based; no GUI.

- No persistent storage (data lost when program exits). Future improvement: integrate with SQLite or JSON file storage.

- No user authentication for staff.

VIII. Version Control

- Use Git for tracking changes.

- Commit messages should describe functionality added or bugs fixed.

- Include .gitignore for Python cache files and virtual environment folders.

VIIII. License

- This project is open-source and free to use for educational purposes.
