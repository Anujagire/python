import sqlite3
import datetime

class VisitLogger:
    def __init__(self, db_name="visits.db"):  
        self.conn = sqlite3.connect(db_name)  
        self.cursor = self.conn.cursor()
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS visits
                               (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                website TEXT,
                                date TEXT,
                                start_time TEXT,
                                end_time TEXT,
                                duration INTEGER)''')
        self.conn.commit()

    def add_visit(self, website, start_time, end_time): 
        fmt = "%H:%M"
        start = datetime.datetime.strptime(start_time, fmt)
        end = datetime.datetime.strptime(end_time, fmt)
        duration = (end - start).seconds // 60

        self.cursor.execute("INSERT INTO visits (website, date, start_time, end_time, duration) VALUES (?, ?, ?, ?, ?)",
                            (website, datetime.date.today().isoformat(), start_time, end_time, duration))
        self.conn.commit()

    def view_visits(self):
        self.cursor.execute("SELECT * FROM visits")
        for row in self.cursor.fetchall():
            print(row)

    def total_time_by_website(self, website):
        self.cursor.execute("SELECT SUM(duration) FROM visits WHERE website=?", (website,))
        total = self.cursor.fetchone()[0]
        print(f"Total time spent on {website}: {total or 0} mins")

