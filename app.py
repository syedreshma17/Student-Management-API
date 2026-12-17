from flask import Flask, request
import sqlite3
from database import create_table

app = Flask(__name__)

create_table()


def get_db_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return "Student Management System is Running Successfully!"


@app.route("/students", methods=["GET"])
def get_students():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()

    return {"students": [dict(student) for student in students]}
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    conn = get_db_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    conn.close()

    if student is None:
        return {"message": "Student not found"}, 404

    return dict(student)
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    updated_data = request.get_json()

    conn = get_db_connection()

    result = conn.execute(
        "UPDATE students SET name = ?, course = ? WHERE id = ?",
        (updated_data["name"], updated_data["course"], student_id)
    )

    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return {"message": "Student not found"}, 404

    return {"message": "Student updated successfully!"}
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    conn = get_db_connection()

    result = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return {"message": "Student not found"}, 404

    return {"message": "Student deleted successfully!"}


@app.route("/students", methods=["POST"])
def add_student():
    new_student = request.get_json()

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO students (id, name, course) VALUES (?, ?, ?)",
        (new_student["id"], new_student["name"], new_student["course"])
    )
    conn.commit()
    conn.close()

    return {
        "message": "Student added successfully!",
        "student": new_student
    }, 201


if __name__ == "__main__":
    app.run(debug=True)