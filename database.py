import sqlite3

class Database:
    def __init__(self, db_name="students.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pib TEXT,
                group_number TEXT,
                birth_date TEXT,
                average_real REAL,
                average_desired REAL
            )
        """)
        self.conn.commit()

    def insert_student(self, data):
        self.cursor.execute("""
            INSERT INTO students (pib, group_number, birth_date, average_real, average_desired)
            VALUES (?, ?, ?, ?, ?)
        """, (data["pib"], data["group_number"], data["birth_date"], data["average_real"], data["average_desired"]))
        self.conn.commit()

    def update_student(self, pib, new_group):
        self.cursor.execute("UPDATE students SET group_number = ? WHERE pib = ?", (new_group, pib))
        self.conn.commit()

    def delete_student(self, pib):
        self.cursor.execute("DELETE FROM students WHERE pib = ?", (pib,))
        self.conn.commit()

    def fetch_all(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()
