#__init__() method is a special initialization method.
# Inside the class, we defined the __init__() method.
class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course
    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
student1 = Student("Omsai", 22, "Python")
student1.show_details()
