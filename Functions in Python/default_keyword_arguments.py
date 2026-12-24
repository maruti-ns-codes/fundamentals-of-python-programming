# Python allows us to provide default values and pass arguments using parameter names.
# Default Arguments

def student(name, course="Python"):
    print("Name:", name)
    print("Course:", course)
student("Maruti")
student("Rahul", "Java")
print("----------------")
# Keyword Arguments
def employee(name, salary):
    print("Employee:", name)
    print("Salary:", salary)
  
employee(salary=30000, name="Amit")
