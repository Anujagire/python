import sqlite3
import psutil
from datetime import datetime
import time

# Database setup
def create_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect("battery_logs.db")
    return conn

def create_table(conn):
    """Create battery_log table if it doesn't exist."""
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS battery_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        percentage INTEGER,
        plugged_in TEXT,
        log_time TEXT
    )
    """)
    conn.commit()

def log_battery(conn):
    """Log current battery status into database."""
    battery = psutil.sensors_battery()

    if battery is not None:
        percent = battery.percent
        plugged = "Charging" if battery.power_plugged else "Not Charging"
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO battery_log (percentage, plugged_in, log_time) VALUES (?, ?, ?)",
            (percent, plugged, now)
        )
        conn.commit()

        print(f"✅ Logged: {percent}% | {plugged} | {now}")

        # Low battery alert
        if percent <= 20 and not battery.power_plugged:
            print("⚠️ Warning: Your battery is too low! Please charge it.")
    else:
        print("❌ No battery information available.")

def show_logs(conn, limit=5):
    """Show the last N logs from the database."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM battery_log ORDER BY id DESC LIMIT ?", (int(limit),))
    rows = cursor.fetchall()

    print(f"\n📋 Last {limit} Logs:")
    for row in rows:
        print(row)

def main():
    conn = create_connection()
    create_table(conn)

    try:
        for i in range(3):  # Change number of iterations if needed
            log_battery(conn)
            time.sleep(2)

        show_logs(conn, limit=5)
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    main()
