#Python commonly uses three types of methods.
#1.	Instance methods 
#2.	Class methods 
#3.	Static methods 

class Employee:
    company = "TCS Technologies"
    def __init__(self, name):
        self.name = name
    # Instance method
    def display_name(self):
        print("Employee:", self.name)
    # Class method
    @classmethod
    def display_company(cls):
        print("Company:", cls.company)
    # Static method
    @staticmethod
    def welcome_message():
        print("Welcome to the company!")
emp = Employee("OmSai")
emp.display_name()
Employee.display_company()
Employee.welcome_message()
