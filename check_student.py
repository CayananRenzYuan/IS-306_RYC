
import sqlite3

student_id = 1
new_program = "BSIT"

with sqlite3.connect("students.db") as conn:
    cursor = conn.execute(
        "UPDATE students SET program = ? WHERE id = ?",
        (new_program, student_id)
    )

    if cursor.rowcount == 0:
        print("No student found with that ID")
    else:
        print("Student updated")
