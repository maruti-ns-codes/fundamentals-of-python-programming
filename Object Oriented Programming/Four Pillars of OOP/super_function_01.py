#Using super for employee super()
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display_details(self):
        print("Name of the employee:",self.name)
        print("Employee salary:",self.salary)
class Manager(Employee):
    def __init__(self, name, salary, departement):
        super().__init__(name, salary)
        self.departement = departement
    def display_information(self):
        print("Department:",self.departement)

supMangerObj = Manager("Omshivay","6000000","AI daata engineer")
supMangerObj.display_details()
supMangerObj.display_information()
