# Creating Custom Modules
# We can create our own Python modules by writing functions in one Python file and importing that file into another Python program.

# Creating a Custom Module

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

# custom_module_main.py
# Importing Custom Module

import my_module

print("Addition:",
      my_module.addition(10, 5))

print("Subtraction:",
      my_module.subtraction(10, 5))

print("Multiplication:",
      my_module.multiplication(10, 5))

print("Division:",
      my_module.division(10, 5))
