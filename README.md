
# Hotel Management System

A command-line based Hotel Management System developed using **Python** and **MySQL** to efficiently manage hotel operations such as guest registration, room booking, check-in/check-out, and billing.

---

## Features

* Guest Management (Add new guests)
* Room Management (View available rooms)
* Booking System (Room allocation & check-in)
* Checkout & Billing (Automatic bill calculation)
* CRUD Operations for efficient data handling
* Seamless integration between Python and MySQL

---

## Tech Stack

* Programming Language: Python
* Database: MySQL
* Connector: mysql-connector-python

---

## Project Structure

```
hotel-management-system/
│
├── config.py        # Database configuration
├── db.py            # Database connection setup
├── guest.py         # Guest-related operations
├── rooms.py         # Room-related operations
├── booking.py       # Booking and checkout logic
├── main.py          # Main program (CLI interface)
└── README.md        # Project documentation
```

---

## Setup Instructions

### 1. Clone the Repository

```
git clone https://github.com/your-username/hotel-management-system.git
cd hotel-management-system
```

### 2. Install Dependencies

```
pip install mysql-connector-python
```

### 3. Setup MySQL Database

Open MySQL and run:

```sql
CREATE DATABASE hotel_db;
USE hotel_db;

CREATE TABLE guests (
    guest_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(15),
    email VARCHAR(100)
);

CREATE TABLE rooms (
    room_id INT PRIMARY KEY,
    room_type VARCHAR(50),
    price_per_day INT,
    status VARCHAR(20)
);

CREATE TABLE bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    guest_id INT,
    room_id INT,
    check_in DATE,
    check_out DATE,
    total_amount INT,
    FOREIGN KEY (guest_id) REFERENCES guests(guest_id),
    FOREIGN KEY (room_id) REFERENCES rooms(room_id)
);

INSERT INTO rooms VALUES
(101, 'Single', 1000, 'Available'),
(102, 'Double', 2000, 'Available'),
(103, 'Deluxe', 3000, 'Available');
```

---

### 4. Configure Database Connection

Edit `config.py`:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "hotel_db"
}
```

---

### 5. Run the Application

```
python main.py
```

---

## Sample Workflow

1. Add Guest
2. View Available Rooms
3. Book Room
4. Checkout and generate bill

---

## Future Enhancements

* Admin authentication system
* Dashboard and reporting
* Invoice generation (PDF)
* GUI using Tkinter
* Web-based version using Flask/Django

---

## Learning Outcomes

* Designed a relational database with proper schema
* Implemented CRUD operations in Python
* Integrated Python with MySQL
* Built a modular and scalable project structure

---

## Author

Vaishnavi Kesarwani

---

## Contribute

Feel free to fork this repository and improve the project. Contributions are welcome!

---

## License

This project is for educational purposes.
