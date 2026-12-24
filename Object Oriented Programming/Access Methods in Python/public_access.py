#Public members can be accessed from inside and outside the class.
class Student:
    def __init__(self):
        self.name = "OmShivay"
        self.age = 22

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Creating object
s = Student()

# Accessing public variables
print(s.name)
print(s.age)

# Accessing public method
s.display()
