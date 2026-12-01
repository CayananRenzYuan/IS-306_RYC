
import sqlite3

with sqlite3.connect("students.db") as conn:
    rows = conn.execute(
        "SELECT id, name, program FROM students ORDER BY name"
    ).fetchall()

for row in rows:
    print(row)
