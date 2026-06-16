class Person:
    def walk(self):
        print("person is walking")
    def talk(self):
        print("person is talking")
    
class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")
    
class Student(Person):
    def study(Self):
        print("student is studying")


t=Teacher()
s=Student()

print("Teacher:")
t.walk()
t.talk()
t.teach()

print("Student:")
s.talk()
s.walk()
s.study()
