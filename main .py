import csv
import json
import requests
# Function to calculate grade
def calculate_grade(total):
    percentage = total / 3
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"
# Read student records from CSV
def read_students():
    students = []
    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            marks = [
                int(row["Maths"]),
                int(row["Science"]),
                int(row["English"])
            ]
            total = sum(marks)
            grade = calculate_grade(total)
            student = {
                "id": int(row["ID"]),
                "name": row["Name"],
                "total": total,
                "percentage": round(total / 3, 2),
                "grade": grade
            }
            students.append(student)
    return students
# Fetch supplementary data from API
def fetch_api_data():
    try:
        url = "https://jsonplaceholder.typicode.com/users"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        print("API unavailable. Using sample JSON file.")
        with open("sample.json", "r") as file:
            return json.load(file)
# Main program
def main():
    students = read_students()
    api_data = fetch_api_data()
    for student in students:
        for user in api_data:
            if student["id"] == user["id"]:
                student["email"] = user["email"]
                student["city"] = user["address"]["city"]
                break
    with open("result.json", "w") as file:
        json.dump(students, file, indent=4)
    print("Student results saved successfully!")
    for student in students:
        print(student)
main()
“””

FILENAME: student.csv”””
ID,Name,Maths,Science,English
1,Ramana,85,90,80
2,Priyaju,95,92,96
3,Gopal,70,65,75
4,Meera,88,84,90
5,Kishoriju,35,40,38 
“””

FILENAME : sample.json “””
[
    {
        "id": 1,
        "email": "rahul@example.com",
        "address": {"city": "Hyderabad"}
    },
    {
        "id": 2,
        "email": "priya@example.com",
        "address": {"city": "Mumbai"}
    },
    {
        "id": 3,
        "email": "amit@example.com",
        "address": {"city": "Delhi"}
    },
    {
        "id": 4,
        "email": "sneha@example.com",
        "address": {"city": "Chennai"}
    },
    {
        "id": 5,
        "email": "ravi@example.com",
        "address": {"city": "Bangalore"}
    }
]
“””
