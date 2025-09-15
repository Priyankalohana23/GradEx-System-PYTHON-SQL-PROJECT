import sqlite3
import os
from tkinter import messagebox

def create_db():
    try:
        print("Database path:", os.path.abspath("rms.db"))

        con = sqlite3.connect("rms.db")
        cur = con.cursor()

        # Create course table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS course (
                C_Id INTEGER PRIMARY KEY AUTOINCREMENT,
                Name TEXT,
                Duration TEXT,
                Charges TEXT,
                Description TEXT
            )
        """)

        # Create student table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS student (
                roll TEXT PRIMARY KEY,
                name TEXT,
                email TEXT,
                gender TEXT,
                dob TEXT,
                contact TEXT,
                course TEXT,
                admission_date TEXT,
                state TEXT,
                city TEXT,
                pin TEXT,
                address TEXT
            )
        """)

        # Create result table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS result (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roll TEXT,
                name TEXT,
                course TEXT,
                marks_obtained TEXT,
                full_marks TEXT,
                FOREIGN KEY (roll) REFERENCES student(roll)
            )
        """)

        # Create users table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                email TEXT UNIQUE,
                password TEXT
            )
        """)

        # Get user input
        username = input("Enter username: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        # Check if user already exists
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        if cur.fetchone():
            print("User already exists.")
        else:
            cur.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                        (username, email, password))  # Store password as plain text
            print("User added successfully.")

        # Save changes and close connection
        con.commit()
        con.close()
        print("Database and tables created successfully.")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    create_db()
