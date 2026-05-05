from db import get_connection

def view_available_rooms():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM rooms WHERE status='Available'")
    rooms = cursor.fetchall()

    for room in rooms:
        print(room)

    conn.close()