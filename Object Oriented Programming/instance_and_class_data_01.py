#attributes can belong to individual objects or to the class itself.
#An instance variable belongs to a particular object.

class Employee:
    company = "HCL Technologies"
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
emp1 = Employee("OmShivaya", 50000)
emp2 = Employee("Venkateshya", 60000)
emp3 = Employee("OmSai", 8000000)
print(emp1.name)
print(emp2.name)
print(emp3.name)
print(emp1.company)
print(emp2.company)
print(emp3.company)
