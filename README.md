
# Student Management REST API

## Project Overview
A beginner-friendly Student Management REST API built using Python and Flask. It allows users to add, view, update, and delete student records.

## Technologies Used
- Python
- Flask
- SQLite
- REST API
- Requests

## Features
- Add new students
- View all students
- View student details by ID
- Update student information
- Delete student records
- Store student data permanently using SQLite

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /students | View all students |
| GET | /students/1 | View student by ID |
| POST | /students | Add a student |
| PUT | /students/1 | Update a student |
| DELETE | /students/1 | Delete a student |

## How to Run

1. Install Flask:
   `python -m pip install flask`

2. Install Requests:
   `python -m pip install requests`

3. Run the application:
   `python app.py`

4. Open:
   `http://127.0.0.1:5000/students`

## Database
SQLite is used to store student records permanently.
