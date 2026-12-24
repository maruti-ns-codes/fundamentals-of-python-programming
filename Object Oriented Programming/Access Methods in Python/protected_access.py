#Protected members are indicated by a single underscore (_) before the variable or method name.
#Outside access is technically possible, but it is discouraged.
class Employee:
    def __init__(self):
        self.name = "Rahul"
        self._salary = 30000
    def display(self):
        print("Name:", self.name)
        print("Salary:", self._salary)

class Manager(Employee):
    def show_salary(self):
        print("Manager Salary:", self._salary)
# Creating object
emp = Employee()
emp.display()

# Creating child class object
mgr = Manager()
mgr.show_salary()

# Outside access is also possible
print(emp._salary)
