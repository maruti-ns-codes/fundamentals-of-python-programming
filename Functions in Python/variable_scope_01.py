# Global variable: Declared outside a function.
# Local variable: Declared inside a function.
# A local variable is normally accessible only within its function.
salary = 20000
def update_salary():
    global salary
    salary = 30000
update_salary()
print("Updated Salary:", salary)
