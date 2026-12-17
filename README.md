# Student Management API

A RESTful Student Management API built with ASP.NET Core Web API. This project demonstrates CRUD operations and API testing using Postman and Python Requests.

## Features

- Create a new student
- Retrieve all students
- Retrieve a student by ID
- Update student information
- Delete a student
- Test API endpoints using Postman
- Consume API using Python Requests

## Technologies Used

- ASP.NET Core Web API
- C#
- Python
- Python Requests
- Postman
- Git & GitHub

## API Endpoints

Base URL: `http://127.0.0.1:5000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students` | Get all students |
| GET | `/api/students/1` | Get student by ID |
| POST | `/api/students` | Create a student |
| PUT | `/api/students/1` | Update a student |
| DELETE | `/api/students/2` | Delete a student |

## Python Client

Install the Requests library:

```bash
pip install requests
```

Run the Python client:

```bash
python client.py
```

The Python client sends a GET request to retrieve the student list.

## How to Test

1. Run the API server.
2. Open Postman.
3. Send GET, POST, PUT and DELETE requests.
4. Run `client.py` to access the API using Python.

## Learning Objectives

- Understand REST API concepts.
- Learn CRUD operations.
- Practice API testing with Postman.
- Learn how to consume APIs using Python.
- Understand Git and GitHub workflows.

## Author

**Arnab**

GitHub: [Arnab0054](https://github.com/Arnab0054)

## Project Status

Completed — Basic CRUD operations and Python API client implemented.