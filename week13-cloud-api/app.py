
from flask import Flask, request, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Ana"}
]

# Exercise 1: Homepage
@app.get("/")
def home():
    return jsonify(message="Cloud API is running")

# Exercise 2: Greeting API
@app.post("/api/greet")
def greet():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()

    if not name:
        return jsonify(error="name is required"), 400

    return jsonify(message=f"Hello, {name}!"), 200

# Exercise 3: READ students
@app.get("/api/students")
def list_students():
    return jsonify(students)

# Exercise 3: CREATE student
@app.post("/api/students")
def add_student():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()

    if not name:
        return jsonify(error="name is required"), 400

    student = {
        "id": len(students) + 1,
        "name": name
    }

    students.append(student)
    return jsonify(student), 201

if __name__ == "__main__":
    app.run(debug=True)
