#an object is an instance created from that class.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
emp1 = Employee("Omshivaya", 50000)
emp2 = Employee("Venkateshya", 60000)
emp1.display_details()
emp2.display_details()
