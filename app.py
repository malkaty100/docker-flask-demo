import os

from dotenv import load_dotenv
from flask import Flask, jsonify

load_dotenv()
app = Flask(__name__)
print(5)
students = [
    {"id": 1, "name": "Alice", "course": "QA Automation"},
    {"id": 2, "name": "Bob", "course": "DevOps"},
    {"id": 3, "name": "Charlie", "course": "Python"}
]


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the QA Students API, made by Malka",
        "version": "1.0"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/students")
def get_students():
    return jsonify(students)


@app.route("/students/<int:student_id>")
def get_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(student)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
