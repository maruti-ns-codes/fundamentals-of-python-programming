#We will combine:
#1. Hierarchical inheritance
#2. Multiple inheritance
#3. Multilevel inheritance
# Base class
class Employee:
    def company(self):
        print("Company: ABC Technologies")


# First child class
class Developer(Employee):
    def coding(self):
        print("Developer writes Python programs.")


# Second child class
class Manager(Employee):
    def managing(self):
        print("Manager manages the development team.")


# Hybrid inheritance: Multiple inheritance
class SeniorDeveloper(Developer, Manager):
    def experience(self):
        print("Senior Developer has 5 years of experience.")


# Creating object
senior = SeniorDeveloper()

print("--- Senior Developer Details ---")

senior.company()
senior.coding()
senior.managing()
senior.experience()

# Display MRO
print("\nMethod Resolution Order:")
print(SeniorDeveloper.mro())
