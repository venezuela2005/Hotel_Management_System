from db import get_connection

def add_guest():
    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    query = "INSERT INTO guests (name, phone, email) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, phone, email))

    conn.commit()
    conn.close()

    print("Guest added successfully!")