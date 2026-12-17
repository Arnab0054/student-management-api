
import requests

url = "http://127.0.0.1:5000/api/students"

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

print("Student List:")

for student in data["data"]:
    print(student["name"], student["department"])
