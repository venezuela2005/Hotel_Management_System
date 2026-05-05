from db import get_connection
from datetime import datetime

def book_room():
    conn = get_connection()
    cursor = conn.cursor()

    guest_id = int(input("Enter guest ID: "))
    room_id = int(input("Enter room ID: "))
    check_in = input("Enter check-in date (YYYY-MM-DD): ")

    cursor.execute("""
        INSERT INTO bookings (guest_id, room_id, check_in, total_amount)
        VALUES (%s, %s, %s, 0)
    """, (guest_id, room_id, check_in))

    cursor.execute("UPDATE rooms SET status='Occupied' WHERE room_id=%s", (room_id,))

    conn.commit()
    conn.close()

    print("Room booked successfully!")


def checkout():
    conn = get_connection()
    cursor = conn.cursor()

    booking_id = int(input("Enter booking ID: "))
    check_out = input("Enter check-out date (YYYY-MM-DD): ")

    cursor.execute("SELECT room_id, check_in FROM bookings WHERE booking_id=%s", (booking_id,))
    result = cursor.fetchone()

    if not result:
        print("Invalid booking ID")
        return

    room_id, check_in = result

    cursor.execute("SELECT price_per_day FROM rooms WHERE room_id=%s", (room_id,))
    price = cursor.fetchone()[0]

    days = (datetime.strptime(check_out, "%Y-%m-%d") - datetime.strptime(str(check_in), "%Y-%m-%d")).days
    total = days * price

    cursor.execute("""
        UPDATE bookings
        SET check_out=%s, total_amount=%s
        WHERE booking_id=%s
    """, (check_out, total, booking_id))

    cursor.execute("UPDATE rooms SET status='Available' WHERE room_id=%s", (room_id,))

    conn.commit()
    conn.close()

    print(f"Total Bill: ₹{total}")