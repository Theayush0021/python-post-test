class InvalidAgeError(Exception):
    pass
class InvalidMarksErrorr(Exception):
    pass

try:
    name=input("Enter your Name: ")
    age=int(input("enter your age: "))
    marks=float(input("Enter your Marks: "))

    if age < 15 or age>30:
        raise InvalidAgeError("Invalid age- Age must be between 15 to 30")

    if marks < 0 or marks >100:
        raise InvalidMarksErrorr("Invalid marks- Marks must be between 0 to 100")

    print("Student registered successfully!")

except InvalidAgeError as e:
    print(e)

except InvalidMarksErrorr as e:
    print(e)

finally:
    print("Registration process completed")