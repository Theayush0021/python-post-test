import os

with open("employees.txt", "w") as file:
    file.write("Rahul - 10000")
    file.write("Priya - 20000")
    file.write("Aman - 30000")
    file.write("Sneha - 40000")
    file.write("Rohan - 50000")

with open("employees.txt", "r") as file:
    print(file.read())

with open("employees.txt", "a") as file:
    file.write("Karan - 60000")
    file.write("Neha - 10000")

with open("employees.txt", "r") as file:
    print(file.read())

if os.path.exists("employees.txt"):
    print("File exists.")
else:
    print("File does not exist.")


os.remove("employees.txt")
print("File deleted successfully.")