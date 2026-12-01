
import sqlite3

name = "Juan Dela Cruz"
program = "BSIT"

with sqlite3.connect("students.db") as conn:
    conn.execute(
        "INSERT INTO students (name, program) VALUES (?, ?)",
        (name, program)
    )

print("Student saved successfully")
