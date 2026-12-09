import pandas as pd
from database import get_connection

def get_services_report():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM services", conn)
    conn.close()
    return df

def get_payments_report():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM payments", conn)
    conn.close()
    return df

def get_total_paid_per_service():
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT service_id, SUM(amount) AS total_paid
        FROM payments
        GROUP BY service_id
        """,
        conn
    )
    conn.close()
    return df

def get_balance_report():
    services = get_services_report()
    paid = get_total_paid_per_service()

    df = pd.merge(services, paid, left_on="id", right_on="service_id", how="left")
    df["total_paid"] = df["total_paid"].fillna(0)
    df["Balance"] = df["price"] - df["total_paid"]
    return df

def get_total_income():
    conn = get_connection()
    df = pd.read_sql_query("SELECT SUM(amount) AS total FROM payments", conn)
    conn.close()
    return df["total"][0]

def get_total_owed():
    df = get_balance_report()
    return df["Balance"].sum()

def get_income_by_month():
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT strftime('%Y-%m', date) AS month, SUM(amount) AS income
        FROM payments
        GROUP BY month
        """,
        conn
    )
    conn.close()
    return df

def get_customers_report():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM customers", conn)
    conn.close()
    return df

def get_vehicles_report():
    conn = get_connection()
    df = pd.read_sql_query("""
        SELECT v.id, c.name AS owner, v.make, v.model, v.year
        FROM vehicles v
        JOIN customers c ON v.customer_id = c.id
    """, conn)
    conn.close()
    return df

if __name__ == "__main__":
    print(get_services_report())
    print(get_payments_report())
    print(get_total_paid_per_service())
    print(get_balance_report())
    print(get_total_income())
    print(get_total_owed())
    print(get_income_by_month())