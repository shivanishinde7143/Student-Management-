import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("students.db")

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                roll_no TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL,
                year INTEGER NOT NULL CHECK(year BETWEEN 1 AND 6),
                email TEXT DEFAULT '',
                phone TEXT DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def add_student(name, roll_no, course, year, email="", phone=""):
    with connect() as conn:
        conn.execute("""
            INSERT INTO students (name, roll_no, course, year, email, phone)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, roll_no, course, year, email, phone))

def get_students(query=""):
    with connect() as conn:
        if query:
            term = f"%{query}%"
            rows = conn.execute("""
                SELECT * FROM students
                WHERE name LIKE ? OR roll_no LIKE ? OR course LIKE ? OR email LIKE ?
                ORDER BY name COLLATE NOCASE ASC
            """, (term, term, term, term)).fetchall()
        else:
            rows = conn.execute("SELECT * FROM students ORDER BY name COLLATE NOCASE ASC").fetchall()
        return [dict(row) for row in rows]

def update_student(student_id, name, course, year, email="", phone=""):
    with connect() as conn:
        conn.execute("""
            UPDATE students SET name=?, course=?, year=?, email=?, phone=? WHERE id=?
        """, (name, course, year, email, phone, student_id))

def delete_student(student_id):
    with connect() as conn:
        conn.execute("DELETE FROM students WHERE id=?", (student_id,))

def get_stats():
    with connect() as conn:
        row = conn.execute("""
            SELECT COUNT(*) AS total,
                   SUM(CASE WHEN year=1 THEN 1 ELSE 0 END) AS first_year,
                   SUM(CASE WHEN year=2 THEN 1 ELSE 0 END) AS second_year,
                   SUM(CASE WHEN year>=3 THEN 1 ELSE 0 END) AS senior
            FROM students
        """).fetchone()
        return {key: (row[key] or 0) for key in ("total", "first_year", "second_year", "senior")}
