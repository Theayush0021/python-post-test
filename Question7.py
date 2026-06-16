students = {"Rahul", "Ram", "Chotu", "Rahul", "Sneha", "Ram", "Golu"}
print("Students Set:", students)

students.add("Karan")
students.add("Arjun")
print("Updated Set:", students)

marks = {
    "Rahul": 85,
    "Ram": 72,
    "Chotu": 58,
    "Sneha": 90
}

print("Student Results:")
for name, mark in marks.items():
    if mark >= 75:
        print(name, ":", mark,"- Distinction")

    elif mark >= 60:
        print(name, ":", mark,"- Pass")

    else:
        print(name, ":", mark,"- Fail")