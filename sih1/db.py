# db.py
import sqlite3
from datetime import datetime

DB_PATH = "tourist_app.db"

def create_connection():
    return sqlite3.connect(DB_PATH)

def setup_db():
    conn = create_connection()
    cursor = conn.cursor()

    # users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL,
        email TEXT,
        country TEXT,
        purpose TEXT
    )""")

    # sos_alerts table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sos_alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        message TEXT,
        latitude REAL,
        longitude REAL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")

    # visits table - to record location visits (for repeated-location alerts)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS visits (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        place_name TEXT,
        latitude REAL,
        longitude REAL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")

    # schedule table - places with open/close times
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS schedules (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        place_name TEXT,
        description TEXT,
        open_time TEXT,    -- store in HH:MM 24-hour
        close_time TEXT,   -- store in HH:MM
        latitude REAL,
        longitude REAL
    )""")

    # complaints table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        title TEXT,
        description TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")

    conn.commit()
    conn.close()

# Helper methods for new features
def add_visit(user_id, place_name, lat, lon):
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO visits (user_id, place_name, latitude, longitude) VALUES (?, ?, ?, ?)",
                (user_id, place_name, lat, lon))
    conn.commit()
    conn.close()

def get_recent_visits(user_id, lat, lon, within_minutes=30, radius_meters=50):
    """
    Return visit count for same user near given lat/lon within last `within_minutes`.
    Simple distance check: approximate using haversine or rough bounding box.
    We'll use a simple approximate distance in meters using lat/lon degrees.
    """
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("SELECT latitude, longitude, timestamp FROM visits WHERE user_id=? ORDER BY id DESC", (user_id,))
    rows = cur.fetchall()
    conn.close()

    from math import radians, cos, sin, asin, sqrt
    def haversine(lat1, lon1, lat2, lon2):
        # returns meters
        R = 6371000
        dlat = radians(lat2 - lat1)
        dlon = radians(lon2 - lon1)
        a = sin(dlat/2)**2 + cos(radians(lat1))*cos(radians(lat2))*sin(dlon/2)**2
        c = 2 * asin(sqrt(a))
        return R * c

    count = 0
    cutoff = datetime.utcnow().timestamp() - within_minutes * 60
    for rlat, rlon, ts in rows:
        # parse timestamp (SQLite default format)
        try:
            t = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
        except Exception:
            # fallback: ignore format issues
            continue
        if t.timestamp() < cutoff:
            continue
        dist = haversine(lat, lon, rlat, rlon)
        if dist <= radius_meters:
            count += 1
    return count

def add_schedule(place_name, description, open_time, close_time, lat=None, lon=None):
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO schedules (place_name, description, open_time, close_time, latitude, longitude) VALUES (?, ?, ?, ?, ?, ?)",
                (place_name, description, open_time, close_time, lat, lon))
    conn.commit()
    conn.close()

def get_schedules():
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, place_name, description, open_time, close_time, latitude, longitude FROM schedules")
    rows = cur.fetchall()
    conn.close()
    return rows

def add_complaint(user_id, title, description):
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO complaints (user_id, title, description) VALUES (?, ?, ?)",
                (user_id, title, description))
    conn.commit()
    conn.close()
