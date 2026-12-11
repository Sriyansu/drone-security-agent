
import sqlite3
import json

DB_NAME = "database/drone_security.db"


def initialize_database():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS frames (
            timestamp TEXT PRIMARY KEY,
            location TEXT,
            altitude REAL,
            description TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS frame_objects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            object_name TEXT,
            FOREIGN KEY (timestamp)
                REFERENCES frames(timestamp)
        )
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_timestamp
        ON frames(timestamp)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_object
        ON frame_objects(object_name)
    """)

    conn.commit()
    conn.close()


def index_events(events):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for event in events:

        timestamp = event["timestamp"]

        cursor.execute("""
            INSERT OR REPLACE INTO frames
            (timestamp, location, altitude, description)
            VALUES (?, ?, ?, ?)
        """, (
            timestamp,
            event["location"],
            event["altitude"],
            event["description"]
        ))

        cursor.execute("""
            DELETE FROM frame_objects
            WHERE timestamp = ?
        """, (timestamp,))

        for obj in event["objects"]:

            cursor.execute("""
                INSERT INTO frame_objects
                (timestamp, object_name)
                VALUES (?, ?)
            """, (timestamp, obj))

    conn.commit()
    conn.close()


def search_by_object(object_name):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT
            frames.timestamp,
            frames.location,
            frames.altitude,
            frames.description
        FROM frames
        JOIN frame_objects
        ON frames.timestamp = frame_objects.timestamp
        WHERE LOWER(frame_objects.object_name) = LOWER(?)
        ORDER BY frames.timestamp
    """, (object_name,))

    results = cursor.fetchall()

    conn.close()

    return results


def search_by_time(start_time, end_time):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT timestamp, location, altitude, description
        FROM frames
        WHERE timestamp BETWEEN ? AND ?
        ORDER BY timestamp
    """, (start_time, end_time))

    results = cursor.fetchall()

    conn.close()

    return results


def get_all_objects():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT object_name
        FROM frame_objects
        ORDER BY object_name
    """)

    results = cursor.fetchall()

    conn.close()

    return [row[0] for row in results]

