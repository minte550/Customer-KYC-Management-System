
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "customers.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id TEXT PRIMARY KEY,
            first_name TEXT,
            middle_name TEXT,
            last_name TEXT,
            sex TEXT,
            date_of_birth TEXT,
            region TEXT,
            zone TEXT,
            woreda TEXT,
            daily_sales REAL,
            number_of_employees INTEGER
        )
    """)

    connection.commit()
    connection.close()


def insert_customer(customer_data):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO customers VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        customer_data["id"],
        customer_data["first_name"],
        customer_data["middle_name"],
        customer_data["last_name"],
        customer_data["sex"],
        customer_data["date_of_birth"],
        customer_data["region"],
        customer_data["zone"],
        customer_data["woreda"],
        customer_data["daily_sales"],
        customer_data["number_of_employees"]
    ))

    connection.commit()
    connection.close()


def get_all_customers():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM customers")

    customers = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return customers


def get_customer_by_id(customer_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM customers WHERE id = ?",
        (customer_id,)
    )

    customer = cursor.fetchone()

    connection.close()

    if customer:
        return dict(customer)

    return None


def update_customer_record(customer_id, customer_data):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE customers
        SET first_name = ?,
            middle_name = ?,
            last_name = ?,
            sex = ?,
            date_of_birth = ?,
            region = ?,
            zone = ?,
            woreda = ?,
            daily_sales = ?,
            number_of_employees = ?
        WHERE id = ?
    """, (
        customer_data["first_name"],
        customer_data["middle_name"],
        customer_data["last_name"],
        customer_data["sex"],
        customer_data["date_of_birth"],
        customer_data["region"],
        customer_data["zone"],
        customer_data["woreda"],
        customer_data["daily_sales"],
        customer_data["number_of_employees"],
        customer_id
    ))

    connection.commit()

    updated = cursor.rowcount > 0

    connection.close()
    return updated


def delete_customer_record(customer_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM customers WHERE id = ?",
        (customer_id,)
    )

    connection.commit()

    deleted = cursor.rowcount > 0

    connection.close()
    return deleted
