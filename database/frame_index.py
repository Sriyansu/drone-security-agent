
import sqlite3
from pathlib import Path

# ==========================================
# 1. DATABASE CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DB_NAME = BASE_DIR / "drone_security.db"


# ==========================================
# 2. DATABASE CONNECTION AND INITIALIZATION
# ==========================================

def get_connection():

    # Ensure database directory exists
    DB_NAME.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(str(DB_NAME))

    # Enable foreign key constraints
    conn.execute("PRAGMA foreign_keys = ON")

    # Automatically create tables if they don't exist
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
                ON DELETE CASCADE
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

    return conn


def initialize_database():

    conn = get_connection()
    conn.close()

    print("Database initialized successfully!")


# ==========================================
# 3. INDEX SECURITY EVENTS
# ==========================================

def index_events(events):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        for event in events:

            timestamp = event["timestamp"]

            # Insert or update frame information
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

            # Remove previously indexed objects
            cursor.execute("""
                DELETE FROM frame_objects
                WHERE timestamp = ?
            """, (timestamp,))

            # Index detected objects
            for obj in event.get("objects", []):

                cursor.execute("""
                    INSERT INTO frame_objects
                    (timestamp, object_name)
                    VALUES (?, ?)
                """, (timestamp, obj))

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


# ==========================================
# 4. SEARCH EVENTS BY OBJECT
# ==========================================

def search_by_object(object_name):

    conn = get_connection()

    try:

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

        return cursor.fetchall()

    finally:
        conn.close()


# ==========================================
# 5. SEARCH EVENTS BY TIME
# ==========================================

def search_by_time(start_time, end_time):

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                timestamp,
                location,
                altitude,
                description
            FROM frames
            WHERE timestamp BETWEEN ? AND ?
            ORDER BY timestamp
        """, (start_time, end_time))

        return cursor.fetchall()

    finally:
        conn.close()


# ==========================================
# 6. GET ALL DETECTED OBJECTS
# ==========================================

def get_all_objects():

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("""
            SELECT DISTINCT object_name
            FROM frame_objects
            WHERE object_name IS NOT NULL
            ORDER BY object_name
        """)

        results = cursor.fetchall()

        return [row[0] for row in results]

    finally:
        conn.close()


# ==========================================
# 7. GET ALL SECURITY EVENTS
# ==========================================

def get_all_events():

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("""
            SELECT timestamp, location, altitude, description
            FROM frames
            ORDER BY timestamp
        """)

        return cursor.fetchall()

    finally:
        conn.close()


# ==========================================
# 8. DATABASE STATISTICS
# ==========================================

def get_database_stats():

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM frames")
        total_frames = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM frame_objects")
        total_objects = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(DISTINCT object_name)
            FROM frame_objects
        """)
        unique_objects = cursor.fetchone()[0]

        return {
            "total_frames": total_frames,
            "total_object_detections": total_objects,
            "unique_objects": unique_objects
        }

    finally:
        conn.close()


# ==========================================
# 9. INITIALIZE DATABASE ON IMPORT
# ==========================================

initialize_database()
