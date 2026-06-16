import json

students = [
    {"name": "Raju", "age": 20, "city": "Bhopal", "course": "Python", "marks": 85},
    {"name": "Bhim", "age": 21, "city": "Indore", "course": "Java", "marks": 72},
    {"name": "Kaliya", "age": 19, "city": "Pune", "course": "C++", "marks": 65},
    {"name": "laduu", "age": 22, "city": "Nagpur", "course": "Data Science", "marks": 90}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

with open("students.json", "r") as file:
    database = json.load(file)

print("Students with marks > 70: ")
for student in database:
    if student["marks"] > 70:
        print(student)

print("Total number of students:", len(database))