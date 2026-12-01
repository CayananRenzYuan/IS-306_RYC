
import sqlite3

# STEP 1: Connect to the database
conn = sqlite3.connect("students.db")

# STEP 2: Create the students table
conn.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    program TEXT NOT NULL
)
""")

# STEP 3: Insert a student safely
name = "Mika Santos"
program = "BSIS"

conn.execute(
    "INSERT INTO students (name, program) VALUES (?, ?)",
    (name, program)
)

# STEP 4: Save and close
conn.commit()
conn.close()

print("Student saved")
