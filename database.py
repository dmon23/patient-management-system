import sqlite3

DATABASE = "patient_management.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Patient table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        dob TEXT,
        gender TEXT
    )
    """)

    # Care Plan table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS careplans (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT NOT NULL,
        title TEXT NOT NULL,
        goal TEXT,
        expiry TEXT,
        created TEXT,
        FOREIGN KEY (patient_id)
            REFERENCES patients(id)
            ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()
