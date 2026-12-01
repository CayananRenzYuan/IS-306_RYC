

import sqlite3

student_id = 1
new_program = "BSIS"

with sqlite3.connect("students.db") as conn:
    cursor = conn.execute(
        "UPDATE students SET program = ? WHERE id = ?",
        (new_program, student_id)
    )

    print("Rows updated:", cursor.rowcount)
