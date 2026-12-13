
import sqlite3

DB_NAME = "diaexpert.db"


def initialize_database():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                age INTEGER,
                fasting_glucose REAL,
                hba1c REAL,
                random_glucose REAL,
                ogtt REAL,
                symptoms TEXT,
                assessment TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_assessment(age, fasting_glucose, hba1c,
                    random_glucose, ogtt, symptoms,
                    assessment):

    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            INSERT INTO assessments (
                age, fasting_glucose, hba1c,
                random_glucose, ogtt, symptoms,
                assessment
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            age, fasting_glucose, hba1c,
            random_glucose, ogtt,
            ", ".join(symptoms), assessment
        ))


def get_assessments():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute("""
            SELECT * FROM assessments
            ORDER BY id DESC
        """)
        return cursor.fetchall()
