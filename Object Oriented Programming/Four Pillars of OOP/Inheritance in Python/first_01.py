class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id
    def display_details(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
class Developer(Employee):
    def write_code(self):
        print(self.name, "is writing Python code")
developer1 = Developer("Omshivay", 101)
developer1.display_details()
developer1.write_code()
