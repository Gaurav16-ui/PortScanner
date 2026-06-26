import sqlite3
from datetime import datetime
import os

DB_FOLDER = "database"
DB_NAME = "scans.db"
DB_PATH = os.path.join(DB_FOLDER, DB_NAME)


def create_database():
    """
    Create database and table if they don't exist
    """

    os.makedirs(DB_FOLDER, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scan_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        host TEXT NOT NULL,
        port INTEGER NOT NULL,
        service TEXT,
        status TEXT,
        scan_time TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_scan_result(host, port, service, status):
    """
    Save scan result to database
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO scan_history
    (
        host,
        port,
        service,
        status,
        scan_time
    )
    VALUES (?, ?, ?, ?, ?)
    """,
    (
        host,
        port,
        service,
        status,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_all_scans():
    """
    Return all scan records
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM scan_history
    ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records


def search_by_host(host):
    """
    Search scan history by hostname/IP
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM scan_history
    WHERE host LIKE ?
    ORDER BY id DESC
    """, (f"%{host}%",))

    records = cursor.fetchall()

    conn.close()

    return records


def delete_all_history():
    """
    Clear scan history
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM scan_history
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":

    create_database()

    print("Database Created Successfully")

    save_scan_result(
        "127.0.0.1",
        80,
        "http",
        "OPEN"
    )

    print("Test Record Added")

    data = get_all_scans()

    for row in data:
        print(row)