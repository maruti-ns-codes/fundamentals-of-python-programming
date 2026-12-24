#Python supports multiple inheritance, where one child class can inherit from two or more parent classes. 
#It uses Method Resolution Order (MRO) to determine which method is called when names conflict.
#Notice that both parent classes contain a method named skills().
#Python searches for the method according to the Method Resolution Order.
#Important interview points
#1. Python supports multiple inheritance directly.
#2. A child class can inherit from multiple parent classes.
#3. If methods have the same name, MRO determines which implementation is selected.
#4. Python uses the C3 Linearization algorithm to calculate MRO.
#5. You can check MRO using Employee.mro() or Employee.__mro__.
class TechnicalSkills:
    def skills(self):
        print("Technical Skills: Python, Java, SQL")
# Parent Class 2
class CommunicationSkills:
    def skills(self):
        print("Communication Skills: Speaking, Presentation")
# Child Class inheriting from two parents
class Employee(TechnicalSkills, CommunicationSkills):
    def employee_details(self):
        print("Employee Name: Maruti")
        print("Employee ID: 101")
# Creating object
emp = Employee()
emp.employee_details()

# Calling inherited method
emp.skills()

# Display Method Resolution Order
print("\nMethod Resolution Order:")
print(Employee.mro())
