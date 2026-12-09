from database import get_connection

def add_customer(name, phone, email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO customers (name, phone, email) VALUES (?, ?, ?)",
        (name, phone, email)
    )

    new_id = cursor.lastrowid  # id de la fila recien insertada
    conn.commit()
    conn.close()
    return new_id

def add_vehicle(customer_id, make, model, year):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO vehicles (customer_id, make, model, year) VALUES (?, ?, ?, ?)",
        (customer_id, make, model, year)
    )

    conn.commit()
    conn.close()

def add_service(vehicle_id, date, service, price, next_service=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO services (vehicle_id, date, service, next_service, price) VALUES (?, ?, ?, ?, ?)",
        (vehicle_id, date, service, next_service, price)
    )

    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

def add_payment(service_id, date, amount):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO payments (service_id, date, amount) VALUES (?, ?, ?)",
        (service_id, date, amount)
    )

    conn.commit()
    conn.close()

def find_customer_by_phone(phone):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM customers WHERE phone = ?",
        (phone,)
    )

    row = cursor.fetchone()
    conn.close()
    if row is None:
        return None
    else:
        return row[0]


if __name__ == "__main__":
        john_id = add_customer("John Smith", "915-555-0123", "jsmith@email.com")
        add_vehicle(john_id, "Ford", "Focus", 2008)
        service_id = add_service(1, "2026-11-26", "Oil change", 65.0, "Brakes")
        add_payment(service_id, "2026-11-26", 30.0)
        add_payment(service_id, "2026-12-03", 35.0)
        add_service(1, "2026-12-10", "Brakes", 120.0)
        print("Dates created.")