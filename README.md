# Student Management API

A simple Student Management REST API built using Python. This project supports CRUD operations and stores student information in a JSON file.

## Features

- Get all students
- Get student by ID
- Add a new student
- Update student information
- Delete a student
- Filter students by department
- Filter students by semester
- JSON-based data storage
- Python Requests client

## Technologies Used

- Python
- HTTP Server
- JSON
- Requests
- Postman
- Git & GitHub

## Project Structure

```text
Student-Management-API/
│
├── server.py
├── client.py
├── database.json
├── .gitignore
└── README.md
```

## Installation

Install the required Python library:

```bash
pip install requests
```

## How to Run

### 1. Start the API Server

```bash
python server.py
```

Server URL:

```text
http://127.0.0.1:5000
```

### 2. Run Python Client

Open another terminal and run:

```bash
python client.py
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students` | Get all students |
| GET | `/api/students/1` | Get student by ID |
| POST | `/api/students` | Add a student |
| PUT | `/api/students/1` | Update a student |
| DELETE | `/api/students/1` | Delete a student |

## Filtering

Filter students by department:

```text
GET /api/students?department=CSE
```

Filter students by semester:

```text
GET /api/students?semester=3
```

## Author

Arnab

GitHub: https://github.com/Arnab0054/student-management-api
