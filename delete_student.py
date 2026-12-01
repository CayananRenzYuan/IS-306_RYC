
import sqlite3

student_id = 1

with sqlite3.connect("students.db") as conn:
    cursor = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    if cursor.rowcount == 0:
        print("No student found with that ID")
    else:
        print("Student deleted successfully")

    check = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    if check is None:
        print("Confirmed: Student no longer exists")
