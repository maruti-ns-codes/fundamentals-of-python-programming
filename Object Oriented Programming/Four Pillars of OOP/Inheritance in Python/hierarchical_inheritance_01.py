# Hierarchical inheritance means multiple child classes inherit from the same parent class
# Parent class
class Employee:
    def company(self):
        print("Company: ABC Technologies")

    def employee_details(self):
        print("All employees work in the same company.")


# First child class
class Developer(Employee):
    def work(self):
        print("Developer writes Python programs.")


# Second child class
class Manager(Employee):
    def work(self):
        print("Manager manages the team.")


# Third child class
class Designer(Employee):
    def work(self):
        print("Designer creates website designs.")


# Creating objects
dev = Developer()
mgr = Manager()
des = Designer()

# Developer details
print("--- Developer ---")
dev.company()
dev.work()

# Manager details
print("\n--- Manager ---")
mgr.company()
mgr.work()

# Designer details
print("\n--- Designer ---")
des.company()
des.work()
