
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json

DATABASE_FILE = "database.json"


# Read database
def load_database():
    with open(DATABASE_FILE, "r") as file:
        return json.load(file)


# Save database
def save_database(data):
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


class StudentAPI(BaseHTTPRequestHandler):

    # Send JSON response
    def send_json(self, status, data):
        response = json.dumps(data).encode()

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)

    # Read JSON request body
    def read_json_body(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        return json.loads(body)

    # GET: Read students
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        params = parse_qs(parsed.query)

        database = load_database()
        students = database["students"]

        if path == "/api/students":

            department = params.get("department", [None])[0]
            semester = params.get("semester", [None])[0]

            if department:
                students = [
                    s for s in students
                    if s["department"] == department
                ]

            if semester:
                students = [
                    s for s in students
                    if s["semester"] == int(semester)
                ]

            self.send_json(200, {
                "success": True,
                "data": students
            })
            return

        parts = path.split("/")

        if len(parts) == 4 and parts[1] == "api" and parts[2] == "students":
            try:
                student_id = int(parts[3])
            except ValueError:
                self.send_json(400, {
                    "success": False,
                    "error": "Invalid student ID"
                })
                return

            for student in students:
                if student["id"] == student_id:
                    self.send_json(200, {
                        "success": True,
                        "data": student
                    })
                    return

            self.send_json(404, {
                "success": False,
                "error": "Student not found"
            })
            return

        self.send_json(404, {
            "success": False,
            "error": "Endpoint not found"
        })

    # POST: Add student
    def do_POST(self):
        if self.path != "/api/students":
            self.send_json(404, {"error": "Endpoint not found"})
            return

        try:
            data = self.read_json_body()
            database = load_database()
            students = database["students"]

            new_id = max(
                (s["id"] for s in students), default=0
            ) + 1

            student = {
                "id": new_id,
                "name": data["name"],
                "department": data["department"],
                "semester": data["semester"],
                "cgpa": data["cgpa"]
            }

            students.append(student)
            save_database(database)

            self.send_json(201, {
                "success": True,
                "message": "Student created successfully",
                "data": student
            })

        except Exception as e:
            self.send_json(400, {
                "success": False,
                "error": str(e)
            })

    # PUT: Update student
    def do_PUT(self):
        parts = urlparse(self.path).path.split("/")

        if len(parts) != 4 or parts[1] != "api" or parts[2] != "students":
            self.send_json(404, {"error": "Invalid endpoint"})
            return

        try:
            student_id = int(parts[3])
            data = self.read_json_body()

            database = load_database()
            students = database["students"]

            for student in students:
                if student["id"] == student_id:
                    student["name"] = data["name"]
                    student["department"] = data["department"]
                    student["semester"] = data["semester"]
                    student["cgpa"] = data["cgpa"]

                    save_database(database)

                    self.send_json(200, {
                        "success": True,
                        "message": "Student updated successfully",
                        "data": student
                    })
                    return

            self.send_json(404, {"error": "Student not found"})

        except Exception as e:
            self.send_json(400, {"error": str(e)})

    # DELETE: Remove student
    def do_DELETE(self):
        parts = urlparse(self.path).path.split("/")

        if len(parts) != 4 or parts[1] != "api" or parts[2] != "students":
            self.send_json(404, {"error": "Invalid endpoint"})
            return

        try:
            student_id = int(parts[3])
            database = load_database()
            students = database["students"]

            for student in students:
                if student["id"] == student_id:
                    students.remove(student)
                    save_database(database)

                    self.send_json(200, {
                        "success": True,
                        "message": "Student deleted successfully"
                    })
                    return

            self.send_json(404, {"error": "Student not found"})

        except Exception as e:
            self.send_json(400, {"error": str(e)})


# Start server
server = HTTPServer(("", 5000), StudentAPI)

print("Student API running on port 5000...")
server.serve_forever()
